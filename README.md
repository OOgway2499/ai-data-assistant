# AI Data Analysis Assistant

A small software product where a user uploads a CSV dataset and asks a question about the data. The AI safely analyzes it using Grok LLM and returns structured insights.

## Project Structure
- `backend/`: Flask application, SQLite DB, AI Agent
- `frontend/`: React Vite application

## Setup Instructions

### Backend
1. `cd backend`
2. `python -m venv venv`
3. `venv\Scripts\activate` (Windows)
4. `pip install -r requirements.txt`
5. Set environment variable: `set GROK_API_KEY=your_key_here`
6. `python app.py`

### Frontend
1. `cd frontend`
2. `npm install`
3. `npm run dev`

### Tests
Run `pytest` inside the `backend` folder to run unit tests.
