# LLM Foundations & How Models Reason

## Project Overview

This project explores the fundamentals of Large Language Models (LLMs) through practical experiments using Python and Ollama.

The main goal is to understand how LLMs respond to prompts, how temperature affects responses, and how different models perform in terms of token usage and latency.

## Technologies Used

- Python 3.12.4
- Ollama
- Qwen 2.5 (0.5B)
- DeepSeek-R1 (1.5B)
- Python Requests Library
- Visual Studio Code

## Project Experiments

### 1. Temperature Experiment

Tested Qwen 2.5 (0.5B) using three temperature settings:

- 0.1
- 0.5
- 1.0

Compared the generated responses, token counts and latency.

### 2. Model Comparison

Compared two locally running models:

- Qwen 2.5 (0.5B)
- DeepSeek-R1 (1.5B)

Used the same arithmetic problem to compare response correctness, output length and latency.

### 3. Token Tracking

Recorded:
- Input tokens
- Output tokens

### 4. Latency Measurement

Measured the time taken by each model to generate responses using Ollama's API timing information.

## Project Structure

```text
LLM-Foundations/
│
├── experiments/
│   └── experiment_results.md
│
├── first_script.py
└── README.md
```

## How to Run

1. Install Python.
2. Install Ollama.
3. Download the required models using Ollama.
4. Install the Python requests library:

   `python -m pip install requests`

5. Start Ollama.
6. Run the Python program:

   `python first_script.py`

## Key Learnings

- Fundamentals of LLMs and tokens.
- Temperature and sampling.
- Fast models versus reasoning-focused models.
- API communication using Python.
- Token usage and latency measurement.
- Hallucinations and model limitations.

## Conclusion

This project provided hands-on experience with local language models, API integration and model performance experiments using free tools.