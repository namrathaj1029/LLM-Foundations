# LLM Foundations – Experiment Results

## 1. Project Setup

- Programming Language: Python 3.12.4
- Local Model Runtime: Ollama 0.40.22
- API: Ollama Local REST API
- Python Libraries: requests
- Hardware: 16 GB RAM
- Models:
  - Qwen 2.5 (0.5B)
  - DeepSeek-R1 (1.5B)

## 2. Temperature Experiment

Model: Qwen 2.5 (0.5B)

Prompt: Explain what an LLM is in simple words.

| Temperature | Input Tokens | Output Tokens | Latency |
|---|---:|---:|---:|
| 0.1 | 40 | 94 | 2.48 sec |
| 0.5 | 40 | 84 | 1.33 sec |
| 1.0 | 40 | 100 | 1.57 sec |

### Observation

The responses varied in wording and length across the three temperature settings. Temperature affects the randomness of token selection, but higher temperature does not always produce longer responses. Latency also varied between runs.

## 3. Model Comparison Experiment

Prompt: A shopkeeper has 20 apples. He sells 8 apples in the morning and buys 5 more in the afternoon. How many apples does he have now? Explain step by step.

| Metric | Qwen 2.5 (0.5B) | DeepSeek-R1 (1.5B) |
|---|---:|---:|
| Input Tokens | 68 | 42 |
| Output Tokens | 163 | 278 |
| Latency | 6.95 sec | 15.77 sec |
| Correct Answer | Yes | Yes |

### Observation

Both models produced the correct answer of 17 apples. Qwen was faster and generated a shorter response, while DeepSeek-R1 provided a more detailed explanation.

## 4. Conclusion

This project helped me understand LLM concepts, API communication, token usage, temperature settings and latency measurement.

I also learned how to run local AI models using Ollama and connect them to Python through a REST API without paid API credits.

All measurements were collected from local experiments and may vary between runs.