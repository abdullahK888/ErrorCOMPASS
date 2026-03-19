# ErrorCOMPASS 🧭
> AI-powered log intelligence platform that ingests, analyzes, and visualizes infrastructure logs in real time.

## Architecture
```
log_generator → Filebeat → Elasticsearch → Kibana
                                ↓
                          AI Analysis (Groq LLM)
                                ↓
                        insights → Elasticsearch
```

## Stack
- **Log Generator** — Python script simulating realistic application logs
- **Filebeat** — Ships logs to Elasticsearch in real time
- **Elasticsearch** — Stores and indexes all logs and AI insights
- **Kibana** — Visualizes logs and insights on a live dashboard
- **Groq LLM (llama-3.3-70b)** — Analyzes logs every 60s, detects issues, recommends fixes

## Features
- Real-time log ingestion pipeline
- AI-powered root cause analysis every 60 seconds
- Severity classification (ok / warning / critical)
- Actionable recommendations generated automatically
- Fully containerized with Docker Compose

## Quick Start
```bash
git clone https://github.com/abdullahK888/ErrorCOMPASS.git
cd ErrorCOMPASS
echo "GROQ_API_KEY=your_key_here" > .env
docker compose up --build
```
Open Kibana at `http://localhost:5601`

## Project Structure
```
ErrorCOMPASS/
├── log_generator/       # Synthetic log producer
├── log_ingestion/       # Filebeat config
├── ai_analysis/         # Groq LLM analysis service
├── Dashboard/           # Kibana dashboard (Phase 2)
└── docker-compose.yml
```

## Roadmap
- [x] Phase 1 — Log ingestion pipeline + AI analysis
- [ ] Phase 2 — Kibana dashboard with live visualizations
- [ ] Phase 3 — Alerting system
