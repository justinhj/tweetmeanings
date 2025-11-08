# Gemini Code Assistant Context

## Project Overview

This project is a Python command-line tool called "tweetmeanings". Its purpose is to take a text string as input and use the OpenRouter API to generate embeddings for that text. The model used for generating embeddings is "qwen/qwen3-embedding-0.6b".

The main logic is contained in `main.py`. It uses the `requests` library to make a POST request to the OpenRouter embeddings endpoint.

## Building and Running

### Prerequisites

*   Python 3.12 or higher.
*   An OpenRouter API key.

### Running the application

1.  **Set the API Key:**
    Export your OpenRouter API key as an environment variable:
    ```bash
    export OPENROUTER_API_KEY="your_api_key_here"
    ```

2.  **Run the script:**
    Execute the main script with the text you want to get embeddings for as the first argument:
    ```bash
    python main.py "Your text string goes here"
    ```

## Development Conventions

*   **Dependency Management:** The project uses `uv` for managing dependencies, as indicated by the `uv.lock` file.
*   **Entry Point:** The main entry point of the application is the `main` function in `main.py`.
*   **Configuration:** The OpenRouter API key is configured via an environment variable `OPENROUTER_API_KEY`.
