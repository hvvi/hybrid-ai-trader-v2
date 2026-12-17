import os
import json
import urllib.request
import urllib.error

key = os.environ.get("GROQ_API_KEY")

if not key:
    raise SystemExit("GROQ_API_KEY is missing")

payload = {
    "model": "openai/gpt-oss-120b",
    "messages": [
        {
            "role": "user",
            "content": "Reply with the word OK"
        }
    ],
    "max_completion_tokens": 100
}

request = urllib.request.Request(
    "https://api.groq.com/openai/v1/chat/completions",
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json"
    },
    method="POST"
)

try:
    with urllib.request.urlopen(request, timeout=30) as response:
        print("Groq API: SUCCESS")
        print("HTTP:", response.status)

except urllib.error.HTTPError as error:
    print("Groq HTTP:", error.code)

    try:
        data = json.loads(error.read().decode("utf-8"))
        details = data.get("error", {})

        print("Type:", details.get("type"))
        print("Code:", details.get("code"))

    except (ValueError, UnicodeDecodeError, AttributeError):
        print("Could not parse error response")

    raise SystemExit(1)
