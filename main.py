import requests
import json
import os
import sys
import duckdb

DB_FILE = 'tweets.db'


def setup_database():
    """Creates the database and table if they don't exist."""

    # DuckDB will create this file if it doesn't exist.
    con = duckdb.connect(DB_FILE)

    # Create a table. We use VARCHAR for text and DOUBLE[] for the embedding.
    # DOUBLE[] is DuckDB's way of storing a list (array) of floating-point numbers.
    con.execute("""
        CREATE TABLE IF NOT EXISTS tweet_embeddings (
            tweet_id    VARCHAR PRIMARY KEY,
            full_text   VARCHAR,
            embedding   DOUBLE[]
        )
    """)

    print(f"Database '{DB_FILE}' setup complete. Table 'tweet_embeddings' is ready.")
    con.close()


def save_embedding(tweet_id, text, embedding_vector):
    """Saves a single tweet and its embedding vector to the database."""

    # Use '?' as placeholders for a prepared statement.
    # This is the safe way to insert data.
    sql = "INSERT INTO tweet_embeddings (tweet_id, full_text, embedding) VALUES (?, ?, ?)"

    try:
        con = duckdb.connect(DB_FILE)
        con.execute(sql, [tweet_id, text, embedding_vector])
        con.close()
        print(f"Successfully saved embedding for tweet_id: {tweet_id}")

    except duckdb.ConstraintException:
        print(f"Error: Tweet with ID {tweet_id} already exists.")
    except Exception as e:
        print(f"An error occurred: {e}")


def get_embedding(tweet_id):
    """Retrieves a single embedding by its tweet_id."""

    con = duckdb.connect(DB_FILE)

    try:
        # Query the database
        result = con.execute(
            "SELECT tweet_id, full_text, embedding FROM tweet_embeddings WHERE tweet_id = ?",
            [tweet_id]
        ).fetchone() # Use fetchone() to get a single result

        con.close()

        if result:
            print("\n--- Found Tweet ---")
            print(f"ID: {result[0]}")
            print(f"Text: {result[1]}")
            print(f"Embedding (first 5 dims): {result[2][:5]}...")
            print(f"Embedding Type: {type(result[2])}")
            return result
        else:
            print(f"\nNo tweet found with ID: {tweet_id}")
            return None

    except Exception as e:
        print(f"An error occurred while fetching: {e}")
        con.close()
        return None


def main():
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        print("Error: OPENROUTER_API_KEY environment variable not set.", file=sys.stderr)
        sys.exit(1)

    if len(sys.argv) < 2:
        print("Usage: python main.py <path_to_tweets_file>", file=sys.stderr)
        sys.exit(1)
    file_path = sys.argv[1]

    setup_database()

    try:
        with open(file_path, 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}", file=sys.stderr)
        sys.exit(1)

    for i in range(0, len(lines), 2):
        tweet_id = lines[i].strip()
        if i + 1 < len(lines):
            full_text = lines[i+1].strip()
            print(f"Processing tweet {tweet_id}...")

            response = requests.post(
                url="https://openrouter.ai/api/v1/embeddings",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "tweetmeaning.org",
                    "X-Title": "tweetmeaning",
                },
                data=json.dumps({
                    "model": "qwen/qwen3-embedding-0.6b",
                    "input": full_text,
                    "encoding_format": "float"
                })
            )

            if response.status_code != 200:
                print(f"Error: API request failed for tweet {tweet_id} with status code {response.status_code}", file=sys.stderr)
                print(response.text, file=sys.stderr)
                continue

            response_data = response.json()
            if "data" in response_data and len(response_data["data"]) > 0 and "embedding" in response_data["data"][0]:
                embedding = response_data["data"][0]["embedding"]
                save_embedding(tweet_id, full_text, embedding)
            else:
                print(f"Error: Could not find embedding in the response for tweet {tweet_id}", file=sys.stderr)
                print(response_data, file=sys.stderr)
                continue


if __name__ == "__main__":
    main()
