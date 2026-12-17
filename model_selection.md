# Model Selection Note – LLM Foundations

## 1. Objective

The objective of this experiment was to compare a general-purpose language model and a reasoning-focused model using local API calls through Ollama.

## 2. Models Evaluated

- Qwen 2.5 (0.5B): A small general-purpose language model.
- DeepSeek-R1 (1.5B): A reasoning-focused language model.

## 3. Experimental Results

Both models were tested using the same prompt:

"Explain what an LLM is in simple words."

| Metric | Qwen 2.5 (0.5B) | DeepSeek-R1 (1.5B) |
|---|---:|---:|
| Input Tokens | 40 | 14 |
| Output Tokens | 97 | 1,150 |
| Latency | 4.25 seconds | 70.02 seconds |
| Local API Cost | Free | Free |

## 4. Model Selection

### Qwen 2.5 (0.5B)

Recommended for:
- Simple question answering.
- Short text generation.
- Basic explanations.
- Applications where faster responses are important.

### DeepSeek-R1 (1.5B)

Recommended for:
- Detailed explanations.
- Multi-step problem solving.
- Tasks requiring structured responses.
- Applications where additional response time is acceptable.

## 5. Limitations

- Experiments were conducted on one computer.
- Results may vary depending on hardware and system load.
- Only a small number of prompts were tested.
- The models differ in size and architecture, so this is not a controlled comparison of reasoning ability alone.
- Local API usage has no per-request charge, but it still consumes computing resources.

## 6. Conclusion

Based on the experiments, I would select Qwen 2.5 (0.5B) for simple tasks where response speed is important.

I would consider DeepSeek-R1 (1.5B) for tasks requiring longer explanations and multi-step responses when the additional latency is acceptable.

The final model selection should depend on task complexity, response quality, speed and available hardware.