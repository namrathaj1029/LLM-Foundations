
import requests
import csv
import os

# Connect to Ollama API
url = "http://localhost:11434/api/generate"

# Choose model and prompt
print("Choose an AI Model:")
print("1. Qwen 2.5 (Fast Model)")
print("2. DeepSeek-R1 (Reasoning Model)")

choice = input("Enter your choice (1 or 2): ")

if choice == "1":
    model = "qwen2.5:0.5b"
elif choice == "2":
    model = "deepseek-r1:1.5b"
else:
    print("Invalid choice!")
    exit()

prompt = input("Enter your prompt: ")

while True:
    try:
        temperature = float(input("Enter temperature (0.1 to 1.0): "))

        if 0.1 <= temperature <= 1.0:
            break
        else:
            print("Please enter a value between 0.1 and 1.0.")

    except ValueError:
        print("Invalid input! Please enter a number.")

# Prepare API request
data = {
    "model": model,
    "prompt": prompt,
    "stream": False,
    "options": {
        "temperature": temperature
    }
}

# Send request
try:
    response = requests.post(url, json=data, timeout=120)
    response.raise_for_status()
    result = response.json()

except requests.exceptions.ConnectionError:
    print("Error: Ollama is not running. Please start Ollama.")
    exit()

except requests.exceptions.Timeout:
    print("Error: The model took too long to respond.")
    exit()

except requests.exceptions.HTTPError as error:
    print("API Error:", error)
    exit()
result = response.json()

# Extract performance details
input_tokens = result["prompt_eval_count"]
output_tokens = result["eval_count"]
latency = result["total_duration"] / 1_000_000_000

# Display results
print("AI Response:")
print(result["response"])

print("\n--- Performance Details ---")
print("Model:", model)
print("Temperature:", temperature)
print("Input Tokens:", input_tokens)
print("Output Tokens:", output_tokens)
print("Latency:", round(latency, 2), "seconds")

# Save results to CSV
os.makedirs("results", exist_ok=True)
file_path = os.path.join("results", "experiment_log.csv")

file_exists = os.path.exists(file_path)

with open(file_path, "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    if not file_exists:
        writer.writerow([
            "Model",
            "Temperature",
            "Input Tokens",
            "Output Tokens",
            "Latency"
        ])

    writer.writerow([
        model,
        temperature,
        input_tokens,
        output_tokens,
        round(latency, 2)
    ])

print("\nExperiment saved successfully!")
