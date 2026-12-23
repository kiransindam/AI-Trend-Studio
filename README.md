# Autonomous Weekly AI News Digest Agent
Python 3.12. Windows: run setup.bat, fill .env with a free API key and exact model name from https://aistudio.google.com/ or https://console.groq.com/ (no billing), then run run.bat. One provider is sufficient. Alternatively install requirements in a venv and run `python -m ai_news_agent.main`. Tests: `python -m pytest -q`.

```mermaid
graph TD
 A[Public RSS and APIs] --> B[Pydantic and date filter]
 B --> C[URL and title dedupe]
 C --> D[Gemini or Groq clustering]
 D --> E[Validate IDs and scores]
 E --> F[Markdown and PDF]
```
Rubric: engineering impact 0–5, novelty 0–3, evidence 0–2, hype penalty 0–3, source-type coverage bonus 0–1 (not proof of independent reporting). Up to 60 candidates are selected round-robin to control cost. Social search may be empty. Feed availability and free model names change. No invented sample report is included. After a successful real run, inspect the report and copy its Markdown to sample_digest.md. Review word count, PDF page count, factual claims, and links before submission. PDF is a basic text rendering. If both LLM providers fail, raw data remains but no new digest is produced.

GitHub: create a public repository, commit files excluding .env, add API keys under Settings > Secrets and variables > Actions > Secrets, model names under Variables. Run Weekly AI digest manually from Actions. Download artifact. Schedule is Wednesday 02:30 UTC / 08:00 IST; idle public repositories may have schedules disabled after 60 days. Never enable paid billing. Standard public runners are intended to be free. Check provider limits yourself.

## AI Pulse dashboard
Run setup.bat, configure .env, then double-click dashboard.bat (or run `python -m streamlit run dashboard.py` in the activated environment). Use the sidebar to generate reports, explore sources and export reports. No demo data is fabricated. The dashboard is local and has no authentication; do not expose it publicly without access controls.

## AI Trend Studio website (replaces Streamlit)
Run setup.bat, configure .env with available provider models, then dashboard.bat. Open http://127.0.0.1:8000. Click Refresh trends (no AI key needed for collection). Chat uses collected evidence, with local headline search fallback. Weekly digest still requires a working AI provider. Copy your old output/raw_news.json into output/ to reuse collected news. The 30-day filter only shows locally available articles; collection covers seven days. Trends are keyword-classified and ordered by recency, not measured popularity. This is a local single-user prototype, not a public authenticated service. No streaming or persistent chat history. Social search is best effort. Existing GitHub workflow remains for weekly digest.
