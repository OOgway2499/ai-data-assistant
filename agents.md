# AI Agents

## AIAgent
**File:** `backend/agents/ai_agent.py`
**Rules:** `backend/agents/prompts/agent_rules.md`

### Responsibilities
- Applies rules from `agent_rules.md`.
- Builds safe prompt with dataset summary.
- Validates output JSON.
- Blocks unsafe responses or malformed JSON.
- Provides a mock fallback if API key is missing or fails.
