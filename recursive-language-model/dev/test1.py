# ignore the red line-> the package resides inside uv (to see: uv pip list)
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"))

from rlm import RLM

rlm = RLM(
    backend="gemini",
    backend_kwargs={
        # gemini-3.6-flash / 3.8-flash are returning 503/504 or empty turns; flash-lite is reliable
        "model_name": "gemini-3.5-flash-lite",
        "timeout": 60.0,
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