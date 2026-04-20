# AI Homework 4 - Simple LLM Summarizer

This is a beginner-friendly Python project that sends text to an LLM API and compares three summary styles:

1. **One-sentence summary**
2. **Bullet-point summary**
3. **Beginner-friendly summary**

The script uses the **same input text** with different prompts so you can compare how prompt wording changes the output.

## What this project does

- Reads two sample texts from `main.py`
- Sends each text to an LLM with 3 different prompt styles
- Prints the prompt type and model output in the terminal
- Includes basic error handling for request failures
- Keeps API logic in a separate function (`call_llm`)

## Project files

- `main.py` - main script and prompt testing logic
- `requirements.txt` - Python dependencies
- `.env.example` - example environment variable file
- `README.md` - setup and usage instructions

## Install dependencies

```bash
pip install -r requirements.txt
```

## Set the API key

1. Copy `.env.example` to `.env`
2. Add your real API key

```bash
cp .env.example .env
```

Then edit `.env` (use one provider):

```env
# Option 1: xAI
XAI_API_KEY=your_real_xai_key_here
MODEL_NAME=grok-3-mini

# Option 2: Groq
# GROQ_API_KEY=your_real_groq_key_here
# MODEL_NAME=llama-3.1-8b-instant
```

## Run the script

```bash
python main.py
```

When you run it, you can choose:

- `1` Demo mode (uses the 2 sample texts in `main.py`)
- `2` Paste your own text in terminal

If you choose `2`, paste your text and finish by typing:

```text
END
```

on a new line.

Example:

```text
Enter 1 or 2: 2
Paste your text below. Type END on a new line to finish:
Artificial intelligence helps students learn at their own pace.
It can give quick feedback and support teachers.
END
```

## What I learned from comparing outputs

- Prompt wording strongly changes the style and level of detail in the answer.
- A one-sentence prompt forces compression and the model focuses on the main point.
- Bullet-point prompts make outputs easier to scan quickly.
- Beginner-friendly prompts simplify vocabulary and sentence structure.
- Testing the same text with multiple prompts is a practical way to understand prompt engineering basics.

## Notes

- The script automatically detects provider:
  - Uses `XAI_API_KEY` first (xAI endpoint)
  - Otherwise uses `GROQ_API_KEY` (Groq endpoint)
- You can override model and endpoint using `MODEL_NAME` and `API_URL`.
