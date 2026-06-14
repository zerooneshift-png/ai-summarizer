"""
AI Summarizer - Condense long text into key points.
"""
import os
import requests

class Summarizer:
    def __init__(self, api_key: str = ""):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY", "")

    def summarize(self, text: str, max_s: int = 5) -> str:
        prompt = f"Summarize in at most {max_s} sentences:\n\n{text[:4000]}"
        if not self.api_key:
            return text[:200] + "..."
        resp = requests.post("https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {self.api_key}"},
            json={"model": "gpt-3.5-turbo", "messages": [{"role": "user", "content": prompt}]}, timeout=30)
        return resp.json().get("choices",[{}])[0].get("message",{}).get("content","")

    def summarize_file(self, path: str) -> str:
        with open(path, "r", encoding="utf-8") as f:
            return self.summarize(f.read())

if __name__ == "__main__":
    s = Summarizer()
    print(s.summarize("Artificial intelligence is transforming every industry..."))
