# BudgetWise AI — Smart Shopping Assistant

A Python application that helps users choose products within their budget, similar to an online store with an AI assistant. Built by Khalid Faraj Alsieiari, Application Development graduate, Higher Colleges of Technology, Abu Dhabi.

## Features
- 30-product catalog across electronics, accessories, fashion, home, fitness, beauty and toys (prices in AED)
- Recommendation engine with transparent scoring: rating + needs match + favourite category/brand + value for money, with a human-readable explanation for every recommendation
- Budget guarantee: never recommends products above your budget
- Product search, filtering (price/category/rating/brand) and sorting
- Shopping cart with budget tracking and a cart planner (best product per category within a total budget)
- User preferences that learn from purchases and save/load as JSON
- Web interface plus JSON API (`/api/recommend`, `/api/catalog`), command-line interface, and unit tests

## Project structure
```
budgetwise_ai/   models, catalog, recommender, search, cart, preferences
budgetwise.py    compatibility entry point
app.py           web app (standard library only)
cli.py           command-line interface
test_budgetwise.py
```

## Run
```bash
python app.py            # web app at http://localhost:8000
python cli.py recommend --budget 400 --category electronics --needs bluetooth,battery
python cli.py search bluetooth
python cli.py plan --budget 600 --categories electronics,home
python -m pytest
```

## Tech
Python (standard library only), dataclasses, http.server, argparse, pytest
