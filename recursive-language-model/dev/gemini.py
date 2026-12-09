import json
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

MODEL = "gemini-3.6-flash"

env_file = Path(__file__).with_name(".env")
if env_file.is_file():
    for line in env_file.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        name, separator, value = line.partition("=")
        if separator and name.strip() == "GEMINI_API_KEY":
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
                value = value[1:-1]
            os.environ.setdefault("GEMINI_API_KEY", value)

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY was not found in the environment or dev/.env")

request = Request(
    f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
    data=json.dumps(
        {
            "contents": [
                {
                    "parts": [
                        {"text": "Reply with 'Gemini API is working!' and nothing else."}
                    ]
                }
            ]
        }
    ).encode(),
    headers={
        "Content-Type": "application/json",
        "x-goog-api-key": api_key,
    },
    method="POST",
)

try:
    with urlopen(request, timeout=20) as response:
        result = json.load(response)
except HTTPError as error:
    details = error.read().decode(errors="replace")
    raise RuntimeError(
        f"Gemini API returned HTTP {error.code} for model '{MODEL}': {details}"
    ) from error
except (URLError, TimeoutError) as error:
    raise RuntimeError(
        f"Could not reach Gemini API for model '{MODEL}': {error}"
    ) from error

try:
    answer = result["candidates"][0]["content"]["parts"][0]["text"]
except (IndexError, KeyError, TypeError) as error:
    raise RuntimeError(f"Gemini returned an unexpected response: {result}") from error

print(f"[{MODEL}] {answer.strip()}")
