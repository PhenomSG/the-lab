# ignore the red line-> the package resides inside uv (to see: uv pip list)
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"))

from rlm import RLM

rlm = RLM(
    backend="gemini",
    backend_kwargs={
        # gemini-3.8-flash from gemini.py is currently returning 503/504; swap back when available
        "model_name": "gemini-3.6-flash",
        "timeout": 30.0,    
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