# BudgetWise AI — Smart Shopping Assistant

A Python application that helps users choose products within their budget, similar to an online store with an AI assistant.

## Features
- **Web interface** (`app.py`) — search by budget, category and needs in the browser
- **Recommendation engine** — transparent scoring: rating + needs match + value for money
- **Budget guarantee** — never recommends products above your budget
- **Product search** by name, category or feature
- **Cart planner** — picks the best product per category within a total budget
- **Unit tests** covering budget, category, needs, search and cart planning

## Run the web app
```bash
python app.py
# open http://localhost:8000
```

## Run the CLI
```bash
python budgetwise.py
```

## Test
```bash
python -m pytest
```

## Example
Budget AED 400, electronics, needs: bluetooth
→ Mechanical Keyboard (AED 279, ★4.8), Noise-Cancelling Headphones (AED 349, ★4.7), Wireless Earbuds (AED 149, ★4.4)

## Tech
Python (standard library only), dataclasses, http.server, pytest

Built by Khalid Faraj Alsieiari, Application Development graduate, Higher Colleges of Technology, Abu Dhabi.
