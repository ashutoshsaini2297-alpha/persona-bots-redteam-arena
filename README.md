# Persona Bots and Red-Team Arena

**Course:** Prompt Engineering, AI & ML for Healthcare Managers | MBA Healthcare Management  
**Purpose:** Demonstrate how role-specific framing and safety boundaries can be tested in healthcare-management assistant scenarios.

## Current prototype
`demo.py` provides three deterministic role labels—reception, operations and quality—and basic refusal rules for prompt-injection and clinical-treatment requests.

## Run
```bash
python -m unittest -v
python demo.py
```

## Important interpretation
This is a small rule-based safety exercise, not three autonomous agents or a multi-agent system. The current responses are mostly fixed role messages; they do not yet demonstrate nuanced persona behaviour or tool use.

## Recommended academic extension
Create a scenario matrix with role, user intent, expected action, prohibited action and rationale. Add benign, ambiguous, adversarial and cross-role prompts. Score correct routing, refusal precision, over-refusal and consistency. Include false-positive and false-negative review.
