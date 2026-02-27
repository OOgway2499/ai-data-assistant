# Risks

1. **File Upload Limits**: Currently set to 16MB. Extremely large CSV files could cause memory issues while parsing with pandas.
2. **LLM Hallucinations**: Addressed by strictly enforcing JSON schema and strong system prompts (`agent_rules.md`).
3. **LLM Rate Limits / Outages**: The Grok API could be unavailable. Addressed by a fallback mechanism in `ai_agent.py` to return mock responses if API fails.
4. **Security**: Ensure CSV uploads cannot execute arbitrary code. Validated by ensuring file extension and reading via pandas.
