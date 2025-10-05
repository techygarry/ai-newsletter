# AI Newsletter MVP

A personalized AI newsletter application built with Streamlit.

## Setup

1. **Activate the virtual environment:**
   ```bash
   venv\Scripts\Activate.ps1
   ```

2. **Install dependencies (already done):**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

## Features

- **Topic Selection**: Choose from AI, Machine Learning, Tech Industry, and Startups categories
- **Email Input**: Enter your email to receive personalized newsletters
- **News Sources**: Curated RSS feeds from top industry sources

## News Sources

The application includes RSS feeds from:

- **AI**: OpenAI, Google AI, Anthropic, MIT Technology Review, Towards Data Science
- **Machine Learning**: Papers with Code, Distill.pub, Fast.ai, Google Research
- **Tech Industry**: TechCrunch, The Verge, Ars Technica, Hacker News
- **Startups**: YC Blog, First Round Review, Andreessen Horowitz, Product Hunt

## Next Steps

The current version is a frontend MVP. Backend development will include:
- RSS feed parsing
- AI-powered content summarization
- Email delivery system
- User preference management
