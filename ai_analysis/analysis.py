import time
import json
import os
import requests
from datetime import datetime, timezone

ELASTICSEARCH_HOST = os.getenv("ELASTICSEARCH_HOST", "http://elasticsearch:9200")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def fetch_recent_logs():
    query = {
        "size": 50,
        "sort": [{"@timestamp": "desc"}],
        "query": {
            "range": {
                "@timestamp": {
                    "gte": "now-2m"
                }
            }
        }
    }
    res = requests.post(
        f"{ELASTICSEARCH_HOST}/errorcompass-*/_search",
        json=query,
        headers={"Content-Type": "application/json"}
    )
    hits = res.json().get("hits", {}).get("hits", [])
    return [h["_source"].get("message", "") for h in hits if h["_source"].get("message")]

def analyze_with_groq(logs):
    log_text = "\n".join(logs)
    prompt = f"""You are a log analysis expert. Analyze these logs and provide:
1. A brief summary of system health (1-2 sentences)
2. Top 3 issues detected (if any)
3. Recommended actions

Logs:
{log_text}

Respond in JSON format:
{{"summary": "...", "issues": ["...", "...", "..."], "recommendations": ["...", "...", "..."], "severity": "ok|warning|critical"}}"""

    res = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.3-70b-versatile",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.3
        }
    )
    response = res.json()
    print("Groq response:", response)
    return response["choices"][0]["message"]["content"]

def save_insight(insight_text):
    try:
        # Strip markdown code blocks if present
        clean = insight_text.strip()
        if clean.startswith("```"):
            clean = clean.split("```")[1]
            if clean.startswith("json"):
                clean = clean[4:]
        insight = json.loads(clean.strip())
    except:
        insight = {"summary": insight_text, "severity": "unknown"}

    insight["@timestamp"] = datetime.now(timezone.utc).isoformat()

    requests.post(
        f"{ELASTICSEARCH_HOST}/errorcompass-insights/_doc",
        json=insight,
        headers={"Content-Type": "application/json"}
    )
    print(f"[{insight['@timestamp']}] Insight saved: {insight.get('summary', '')} | Severity: {insight.get('severity', '')}")

if __name__ == "__main__":
    print("AI Analysis service started")
    time.sleep(30)
    while True:
        logs = fetch_recent_logs()
        if logs:
            print(f"Analyzing {len(logs)} logs...")
            insight = analyze_with_groq(logs)
            save_insight(insight)
        else:
            print("No logs found, waiting...")
        time.sleep(60)
