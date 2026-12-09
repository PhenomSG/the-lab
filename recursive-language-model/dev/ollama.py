from openai import APIConnectionError, OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # Required by the SDK, ignored by local Ollama.
)

try:
    response = client.chat.completions.create(
        model="qwen3.5:4b",
        messages=[
            {"role": "user", "content": "give me a star pattern of 4 rows and 4 columns"}
        ],
    )
except APIConnectionError as error:
    raise RuntimeError(
        "Could not connect to Ollama at http://localhost:11434. "
        "Start it with `ollama serve` (or open the Ollama app)."
    ) from error

print(response.choices[0].message.content)
