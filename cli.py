"""Command-line interface: python cli.py recommend --budget 400 --category electronics --needs bluetooth,battery"""
import argparse
from budgetwise_ai import recommend, explain, search, plan_cart, CATALOG, CATEGORIES

def main(argv=None):
    parser = argparse.ArgumentParser(prog="budgetwise", description="BudgetWise AI shopping assistant")
    sub = parser.add_subparsers(dest="command", required=True)
    rec = sub.add_parser("recommend"); rec.add_argument("--budget", type=float, required=True)
    rec.add_argument("--category", choices=CATEGORIES); rec.add_argument("--needs", default="")
    rec.add_argument("--limit", type=int, default=5)
    sea = sub.add_parser("search"); sea.add_argument("keyword")
    plan = sub.add_parser("plan"); plan.add_argument("--budget", type=float, required=True)
    plan.add_argument("--categories", required=True, help="comma separated")
    sub.add_parser("catalog")
    args = parser.parse_args(argv)
    if args.command == "recommend":
        needs = [n.strip() for n in args.needs.split(",") if n.strip()]
        for _, p in recommend(args.budget, args.category, needs, args.limit):
            print(explain(p, args.budget, needs))
    elif args.command == "search":
        for p in search(args.keyword):
            print(f"{p.name} - AED {p.price:.0f} - {p.category} - rating {p.rating}")
    elif args.command == "plan":
        cats = [c.strip() for c in args.categories.split(",") if c.strip()]
        cart, remaining = plan_cart(args.budget, cats)
        for p in cart: print(f"{p.name} - AED {p.price:.0f}")
        print(f"Remaining: AED {remaining:.2f}")
    elif args.command == "catalog":
        for p in CATALOG: print(f"{p.name} | {p.category} | AED {p.price:.0f} | {p.rating}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
