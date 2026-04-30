# Hackathon Team 10 Project (Owner Activation Coach)

## Goal
Provide an MCP framework and tools to help Commercial Strategy teammates and Owner Success Managers diagnose why a new Evolve owner is
stuck and produce a personalized plan to get them to their first booking.

## Design Notes
- Tool descriptions are prompts. The LLM reads them to decide when to call. Each one tells it when to use the tool, not just what it does.
- Required fields are minimal — only owner_id for most. Keeps the LLM from getting stuck on parameter shaping.
- Return shapes aren't in the schema (MCP doesn't formalize output schemas yet) — document them in the server code's docstrings so judges can see them in the demo trace.
- Demo data: for the hackathon, back these with a CSV or a hand-picked set of 5–10 real (anonymized) owners. No need for a live warehouse connection.