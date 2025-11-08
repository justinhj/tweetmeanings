import requests
import json
import os
import sys


def main():
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        print("Error: OPENROUTER_API_KEY environment variable not set.", file=sys.stderr)
        sys.exit(1)

    if len(sys.argv) < 2:
        print("Usage: python main.py <text_to_embed>", file=sys.stderr)
        sys.exit(1)
    input_text = sys.argv[1]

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
            "input": input_text,
            # batch embeddings also supported!
            # "input": ["text1", "text2", "text3"],
            "encoding_format": "float"
        })
    )

    if response.status_code != 200:
        print(f"Error: API request failed with status code {response.status_code}", file=sys.stderr)
        print(response.text, file=sys.stderr)
        sys.exit(1)

    response_data = response.json()
    if "data" in response_data and len(response_data["data"]) > 0 and "embedding" in response_data["data"][0]:
        embedding = response_data["data"][0]["embedding"]
        print("First 10 elements of the embedding:")
        print(embedding[:10])
    else:
        print("Error: Could not find embedding in the response.", file=sys.stderr)
        print(response_data, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
