"""
AI Homework 4 - Simple LLM Text Summarizer

This script sends text to an LLM API and asks for 3 styles of summaries:
1) one-sentence summary
2) bullet-point summary
3) beginner-friendly summary
"""

import os
from typing import Optional

import requests
from dotenv import load_dotenv


# Load variables from .env file (if present)
load_dotenv()


# ----------------------------
# API configuration (easy to swap later)
# ----------------------------
# Priority:
# 1) If XAI_API_KEY exists, use xAI endpoint/model
# 2) Else if GROQ_API_KEY exists, use Groq endpoint/model
# 3) Else show a clear error
XAI_API_KEY = os.getenv("XAI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if XAI_API_KEY:
    API_PROVIDER = "xAI"
    API_KEY = XAI_API_KEY
    API_URL = os.getenv("API_URL", "https://api.x.ai/v1/chat/completions")
    MODEL_NAME = os.getenv("MODEL_NAME", "grok-3-mini")
elif GROQ_API_KEY:
    API_PROVIDER = "Groq"
    API_KEY = GROQ_API_KEY
    API_URL = os.getenv("API_URL", "https://api.groq.com/openai/v1/chat/completions")
    MODEL_NAME = os.getenv("MODEL_NAME", "llama-3.1-8b-instant")
else:
    API_PROVIDER = "None"
    API_KEY = None
    API_URL = ""
    MODEL_NAME = ""


def call_llm(prompt: str, model: str = MODEL_NAME) -> Optional[str]:
    """
    Sends one prompt to the LLM API and returns the model's text response.
    Returns None if something fails.
    """
    if not API_KEY:
        print("Error: No API key found.")
        print("Add one of these to your .env file:")
        print("  XAI_API_KEY=your_key_here")
        print("  GROQ_API_KEY=your_key_here")
        return None

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant that writes clear and concise summaries.",
            },
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.3,
    }

    try:
        print(f"Using provider: {API_PROVIDER} | model: {model}")
        response = requests.post(API_URL, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except requests.exceptions.RequestException as exc:
        print(f"Request failed: {exc}")
        if getattr(exc, "response", None) is not None:
            print(f"API error details: {exc.response.text}")
        return None
    except (KeyError, IndexError, TypeError) as exc:
        print(f"Unexpected response format: {exc}")
        return None


def build_prompt(prompt_type: str, input_text: str) -> str:
    """
    Builds different prompt styles for the same input text.
    """
    if prompt_type == "one_sentence":
        return (
            "Summarize the following text in exactly one sentence:\n\n"
            f"{input_text}"
        )
    if prompt_type == "bullet_points":
        return (
            "Summarize the following text as 3 concise bullet points:\n\n"
            f"{input_text}"
        )
    if prompt_type == "beginner_friendly":
        return (
            "Explain the main idea of the following text for a beginner, "
            "using simple words and short sentences:\n\n"
            f"{input_text}"
        )
    return input_text


def run_demo() -> None:
    """
    Runs the comparison on at least two sample texts.
    """
    sample_texts = [
        (
            "Artificial intelligence is changing education by offering personalized "
            "learning paths, automated feedback, and support tools for both teachers "
            "and students. However, schools must also address privacy, fairness, and "
            "digital access to make sure these tools are used responsibly."
        ),
        (
            "Regular exercise improves heart health, strengthens muscles, and helps "
            "reduce stress. Even short daily walks can improve mood and energy. "
            "Building a consistent routine is often more important than doing very "
            "intense workouts once in a while."
        ),
    ]

    prompt_types = ["one_sentence", "bullet_points", "beginner_friendly"]

    for text_index, text in enumerate(sample_texts, start=1):
        print("\n" + "=" * 70)
        print(f"SAMPLE TEXT {text_index}")
        print("=" * 70)
        print(text)

        for prompt_type in prompt_types:
            prompt = build_prompt(prompt_type, text)
            output = call_llm(prompt)

            print("\n" + "-" * 70)
            print(f"Prompt type: {prompt_type}")
            print("-" * 70)

            if output is None:
                print("No output received (request failed).")
            else:
                print(output)


def run_single_text(input_text: str) -> None:
    """
    Runs all prompt styles for one user-provided text.
    """
    prompt_types = ["one_sentence", "bullet_points", "beginner_friendly"]

    print("\n" + "=" * 70)
    print("YOUR INPUT TEXT")
    print("=" * 70)
    print(input_text)

    for prompt_type in prompt_types:
        prompt = build_prompt(prompt_type, input_text)
        output = call_llm(prompt)

        print("\n" + "-" * 70)
        print(f"Prompt type: {prompt_type}")
        print("-" * 70)

        if output is None:
            print("No output received (request failed).")
        else:
            print(output)


def read_text_from_terminal() -> str:
    """
    Lets the user paste multi-line text in terminal.
    Finish input by typing: END
    """
    print("\nPaste your text below. Type END on a new line to finish:")
    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)
    return "\n".join(lines).strip()


if __name__ == "__main__":
    print("Choose mode:")
    print("1) Demo mode (uses 2 sample texts)")
    print("2) Paste your own text in terminal")
    choice = input("Enter 1 or 2: ").strip()

    if choice == "2":
        user_text = read_text_from_terminal()
        if not user_text:
            print("No text was provided. Exiting.")
        else:
            run_single_text(user_text)
    else:
        run_demo()
