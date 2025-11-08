import requests
import json


def main():
    print("Hello from tweetmeanings!")

    # TODO get the OPENROUTER_API_KEY from the environment and exit if not found
    # TODO the input text should be the first program argument, exit early if not found

    response = requests.post(
      url="https://openrouter.ai/api/v1/embeddings",
      headers={
          "Authorization": "Bearer <OPENROUTER_API_KEY>",
          "Content-Type": "application/json",
          "HTTP-Referer": "tweetmeaning.org",
          "X-Title": "tweetmeaning",
      },
      data=json.dumps({
          "model": "qwen/qwen3-embedding-0.6b",
          "input": "Your text string goes here",
          # "input": ["text1", "text2", "text3"], # batch embeddings also supported!
          "encoding_format": "float"
      })
    )

    # TODO print the response


if __name__ == "__main__":
    main()
