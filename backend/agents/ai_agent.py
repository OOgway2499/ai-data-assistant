import os
import json
import requests
import csv
from typing import Any, Dict, List, Optional
from flask import current_app
from utils.logger import get_logger

logger = get_logger(__name__)

class AIAgent:
    def __init__(self):
        self.rules_path = os.path.join(os.path.dirname(__file__), 'prompts', 'agent_rules.md')
        self.system_rules = self._load_rules()

    def _load_rules(self) -> str:
        try:
            with open(self.rules_path, 'r') as f:
                return f.read()
        except Exception as e:
            logger.error(f"Failed to load agent rules: {str(e)}")
            return "You are a helpful data analysis assistant. Return JSON only."

    def _get_dataset_summary(self, file_path: str) -> Dict[str, Any]:
        """Read columns and sample rows from the CSV to give the LLM real context."""
        try:
            with open(file_path, "r", encoding="utf-8", errors="replace", newline="") as f:
                reader = csv.reader(f)
                header = next(reader, [])
                columns = [c.strip() for c in header if isinstance(c, str) and c.strip()]

                # Read up to 10 sample rows
                sample_rows = []
                for i, row in enumerate(reader):
                    if i >= 10:
                        break
                    sample_rows.append(row)

                # Count total rows (read through the rest)
                row_count = 10 + sum(1 for _ in reader) if sample_rows else 0

                return {
                    "columns": columns,
                    "sample_rows": sample_rows,
                    "total_rows": row_count,
                }
        except Exception as e:
            logger.error(f"Failed to read dataset: {str(e)}")
            return {"columns": [], "sample_rows": [], "total_rows": 0}

    def _build_system_prompt(self, dataset_info: Dict[str, Any], question: str) -> str:
        columns = dataset_info.get("columns", [])
        sample_rows = dataset_info.get("sample_rows", [])
        total_rows = dataset_info.get("total_rows", 0)
        columns_list = ", ".join(columns) if columns else "none"

        # Build a readable sample data table
        sample_text = ""
        if sample_rows:
            header_line = " | ".join(columns)
            separator = " | ".join(["---"] * len(columns))
            data_lines = []
            for row in sample_rows:
                data_lines.append(" | ".join(str(cell).strip() for cell in row))
            sample_text = f"{header_line}\n{separator}\n" + "\n".join(data_lines)

        return (
            f"{self.system_rules}\n\n"
            f"You are analyzing a dataset with {total_rows} rows.\n\n"
            f"Dataset columns: {columns_list}\n\n"
            f"Here are the first {len(sample_rows)} rows of ACTUAL data from the dataset:\n"
            f"{sample_text}\n\n"
            f"User question: {question}\n\n"
            "IMPORTANT: Base your analysis ONLY on the actual columns and data shown above. "
            "Do NOT invent or assume columns that are not listed.\n\n"
            "Return JSON only with fields: analysis (string), recommended_chart (string), columns_used (list of strings from the dataset columns above)."
        )

    def _safe_fallback(self) -> Dict[str, Any]:
        return {
            "analysis": "The system could not safely generate an analysis for this question.",
            "recommended_chart": "none",
            "columns_used": [],
        }

    def _validate_response(self, data: Any) -> Optional[Dict[str, Any]]:
        if not isinstance(data, dict):
            return None

        analysis = data.get("analysis")
        recommended_chart = data.get("recommended_chart")
        columns_used = data.get("columns_used")

        if not isinstance(analysis, str):
            return None
        if not isinstance(recommended_chart, str):
            return None
        if not isinstance(columns_used, list) or not all(isinstance(c, str) for c in columns_used):
            return None

        return {
            "analysis": analysis,
            "recommended_chart": recommended_chart,
            "columns_used": columns_used,
        }

    def analyze(self, dataset_path: str, question: str) -> dict:
        api_key = (
            current_app.config.get('GROK_API_KEY')
            or os.getenv("GROK_API_KEY")
            or os.getenv("groq_api_key")
        )
        if not api_key:
            logger.warning("GROK_API_KEY not found in config, falling back to mock response.")
            return self._safe_fallback()

        dataset_info = self._get_dataset_summary(dataset_path)
        system_prompt = self._build_system_prompt(dataset_info, question)

        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

        api_url = os.getenv("GROK_API_URL", "https://api.groq.com/openai/v1/chat/completions")
        model = os.getenv("GROK_MODEL", "llama-3.3-70b-versatile")

        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question}
            ],
        }

        logger.info("Starting LLM request for dataset analysis.")
        try:
            response = requests.post(api_url, headers=headers, json=payload, timeout=30)
            if not response.ok:
                logger.error(
                    "LLM request failed: status=%s body=%s",
                    response.status_code,
                    (response.text or "")[:500],
                )
                return self._safe_fallback()

            response_data = response.json()

            content = response_data.get("choices", [])[0].get("message", {}).get("content", "")
            if not isinstance(content, str) or not content.strip():
                logger.error("LLM returned empty content.")
                return self._safe_fallback()

            try:
                parsed_json = json.loads(content)
            except json.JSONDecodeError:
                logger.error(
                    "LLM returned malformed JSON string, attempting to extract object. Raw (trimmed): %s",
                    content.strip()[:300],
                )
                # Try to salvage a JSON object from within the content.
                start = content.find("{")
                end = content.rfind("}")
                if start == -1 or end == -1 or end <= start:
                    logger.error("No JSON object found in LLM content; using fallback.")
                    return self._safe_fallback()
                try:
                    parsed_json = json.loads(content[start : end + 1])
                except json.JSONDecodeError:
                    logger.error("Failed to parse extracted JSON segment; using fallback.")
                    return self._safe_fallback()

            validated = self._validate_response(parsed_json)
            if validated is None:
                logger.error("LLM JSON did not match expected schema; using fallback.")
                return self._safe_fallback()

            logger.info("LLM request completed successfully.")
            return validated

        except json.JSONDecodeError:
            logger.error("LLM returned malformed JSON.")
            return self._safe_fallback()
        except ValueError as e:
            # .json() parsing errors also surface as ValueError
            logger.error("Failed to parse LLM HTTP response as JSON: %s", str(e))
            return self._safe_fallback()
        except Exception as e:
            logger.error(f"LLM API call failed: {str(e)}")
            return self._safe_fallback()
