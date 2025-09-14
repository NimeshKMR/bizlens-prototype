# BizLens

BizLens is a mobile-first, AI-powered smart ledger for small shopkeepers and micro-businesses in tier 2–3 cities of India.  
It enables voice + text transaction entry, generates dashboards, and provides predictive AI insights.

## Features
- 🎤 Voice & text transaction entry (local language support)
- 📊 Sales, expenses, and profit dashboards
- 🤖 AI-powered insights (sales trends, inventory warnings, customer behavior)
- 📱 Simple, mobile-first design

## Tech Stack
- **Frontend**: Streamlit for screening prototype (React for 48 hour buildathon)
- **Backend**: FastAPI
- **Database**: SQLite
- **AI**: OpenAI GPT + Whisper

## Setup
1. Clone this repo  
   ```bash
   git clone https://github.com/yourusername/bizlens.git
   cd bizlens
2. Create virtual environment & install dependencies
    python -m venv venv
    venv\Scripts\activate  
    pip install -r requirements.txt
3. Add your .env file based on .env.example.
4. Run the app
   streamlit run app/streamlit_app.py
---