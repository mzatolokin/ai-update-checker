# AI Update Checker

A simple command-line utility to check for software updates using the Perplexity AI API.

## Description

This tool takes a list of software and their current versions, and uses the Perplexity AI API to find the latest stable version for each. It can be configured with a JSON file or use a default list of software.

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/your-username/ai-update-checker.git
    cd ai-update-checker
    ```
2.  Install the dependencies using `uv`:
    ```bash
    uv pip install -r requirements.txt
    ```
3.  Install the development tooling so formatting and linting match the project:
    ```bash
    uv tool install ruff
    uv tool install pre-commit
    ```
    If you prefer `pip`, run `pip install ruff pre-commit` instead.
4.  Enable the pre-commit hooks:
    ```bash
    pre-commit install
    ```
    You can run them manually with:
    ```bash
    pre-commit run --all-files
    ```
5.  Set up your Perplexity AI API key. Create a `.env` file in the root of the project and add the following line:
    ```
    PERPLEXITY_API_KEY=your-api-key
    ```

## Usage

You can run the script in two ways:

1.  **With the default software list:**
    ```bash
    uv run ai-update-checker
    ```
    This will check for updates for the default software list defined in `src/ai_update_checker/software_config.py`.

2.  **With a custom software list:**
    Create a JSON file (e.g., `my_software.json`) with the following format:
    ```json
    [
      {
        "name": "Python",
        "current_version": "3.11.0"
      },
      {
        "name": "Node.js",
        "current_version": "20.0.0"
      }
    ]
    ```
    Then run the script with the `--config` or `-c` flag:
    ```bash
    uv run ai-update-checker -- --config my_software.json
    ```

## How it works

The script loads a list of software from a JSON file or uses a default list. For each software item, it constructs a prompt using a template from the `src/ai_update_checker/prompts` directory and sends it to the Perplexity AI API. The API is expected to return the latest stable version of the software, which is then printed to the console.