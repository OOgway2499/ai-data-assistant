# Architecture

## High-Level Architecture
React Frontend
        ↓
Flask Routes (HTTP Layer)
        ↓
Service Layer (Business Logic)
        ↓
AI Agent (Guardrails)
        ↓
Grok LLM API
        ↓
SQLite Database

## Layer Purposes
| Layer | Purpose |
|-------|---------|
| Routes | Handle HTTP only |
| Services | Application logic |
| Agent | Controls AI safely |
| LLM | Reasoning engine only |
| DB | Persistent state |
