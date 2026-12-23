# AI Trend Studio

### Autonomous AI News Intelligence & Conversational Discovery Platform

AI Trend Studio is an AI-powered platform that collects, filters, analyzes and summarizes recent developments in artificial intelligence through a modern conversational website.


```mermaid
graph TD
 A[Public RSS and APIs] --> B[Pydantic and date filter]
 B --> C[URL and title dedupe]
 C --> D[Gemini or Groq clustering]
 D --> E[Validate IDs and scores]
 E --> F[Markdown and PDF]
```

## Key Features

- ChatGPT-style AI chatbot
- AI trending news discovery
- Category and date-based filtering
- Multi-source news aggregation
- Gemini integration with Groq fallback
- Parallel news collection
- Duplicate news detection
- Automated weekly AI digest
- PDF and Markdown report generation
- Original source references
- Local news search fallback

## Technology Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, FastAPI, Uvicorn
- **Artificial Intelligence:** Gemini, Groq
- **Validation:** Pydantic
- **Automation:** GitHub Actions
- **Storage:** JSON
- **Reporting:** ReportLab

## Data Sources

- YouTube RSS
- Hacker News
- Hugging Face Daily Papers
- Official AI company blogs
- GitHub Releases
- DDGS Search

## System Architecture

News Collection → Data Validation → Deduplication → Trend Classification → AI Processing → Chatbot & Weekly Digest

## Installation

Clone the repository:

`git clone https://github.com/kiransindam/AI-Trend-Studio.git`

Navigate to the project:

`cd AI-Trend-Studio`

Create a virtual environment:

`py -3.12 -m venv .venv`

Activate the environment on Windows CMD:

`.venv\Scripts\activate`

Install dependencies:

`python -m pip install -r requirements.txt`

Create your environment configuration:

`copy .env.example .env`

Configure your Gemini and Groq API keys in the `.env` file.

## Run the Application

`python -m uvicorn app:app --host 127.0.0.1 --port 8000`

Open http://127.0.0.1:8000 in your browser.

## Automated Weekly Digest

The project is designed to generate a weekly AI news digest every Wednesday at 8:00 AM IST using GitHub Actions.

## Screenshots

Application screenshots will be added after successful runtime verification.

## Documentation

Detailed technical documentation, installation instructions, architecture and troubleshooting guides are available in the docs directory once uploaded.

## Current Limitations

- AI generation depends on provider availability and free-tier limits.
- Trend categories use keyword-based classification.
- Production authentication is not implemented.
- Live integration testing is pending.

## Future Enhancements

- Streaming AI responses
- Semantic search and vector database
- Personalized news recommendations
- User authentication
- Email digest delivery
- Cloud deployment

## Author

**Kiran Sindam**

AI Engineering | Data Analytics | Machine Learning

GitHub: https://github.com/kiransindam

Portfolio: https://kiransindam-connect.lovable.app/

---

If you find this project useful, consider giving it a star.
