"""Check that your free NVIDIA API key and model ID work. Usage: python scripts/test_nvidia_api.py"""
import os, sys, json, urllib.request

key = os.environ.get("NVIDIA_API_KEY")
model = os.environ.get("NVIDIA_MODEL")
base = os.environ.get("NVIDIA_BASE_URL", "https://integrate.api.nvidia.com/v1")
if not key or not model:
    sys.exit("Set NVIDIA_API_KEY and NVIDIA_MODEL (see .env.example).")

req = urllib.request.Request(
    f"{base}/chat/completions",
    data=json.dumps({"model": model, "messages": [{"role": "user", "content": "Say OK"}], "max_tokens": 16}).encode(),
    headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
)
with urllib.request.urlopen(req) as r:
    print(json.load(r)["choices"][0]["message"]["content"])
