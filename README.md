# Example Tool

This project demonstrates a simple weather assistant powered by the OpenAI API and a custom tool that returns fake weather data.

## Getting Started

1. Create the virtual environment (the `.venv/` directory is already present if you followed these steps once):
   ```bash
   python3 -m venv .venv
   ```
2. Activate the environment:
   ```bash
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the script:
   ```bash
   python simple_agent.py
   ```

## Notes

- Set the `OPENAI_API_KEY` environment variable before running the script so the OpenAI client can authenticate.
- The `.gitignore` file excludes typical Python artifacts and the `.venv` folder to keep the repository clean.
