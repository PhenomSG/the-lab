# ignore the red line-> the package resides inside uv (to see: uv pip list)
from rlm import RLM

rlm = RLM(
    backend="openai",
    backend_kwargs={
        "model_name": "qwen3.5:4b",
        "base_url": "http://localhost:11434/v1",
        "api_key": "ollama",
    },
    verbose=True,  # For printing to console with rich, disabled by default.
)

print(
    rlm.completion(
        "",
        root_prompt="Print the first 100 powers of two, starting with 1, each on a newline.",
    ).response
)
print("HI")