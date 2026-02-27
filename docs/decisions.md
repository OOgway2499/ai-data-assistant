# Decisions

1. **Framework Choice**: React with Vite for frontend due to simplicity and modern build tooling. Flask for backend to keep it lightweight.
2. **Database**: SQLite chosen for simplicity and zero-config setup.
3. **AI Logic Separation**: The "Agent" layer encapsulates the API call to LLM to enforce strict rules and validate responses, rather than doing it in the service layer. This enforces AI safety boundaries.
