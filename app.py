"""BudgetWise AI web app (Python standard library only).
Run: python app.py -> http://localhost:8000
"""
import html, json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
from budgetwise_ai import recommend, explain, search, CATALOG, CATEGORIES

CSS = "body{font-family:Arial;max-width:860px;margin:40px auto;padding:20px;background:#f6f8fb}.card{background:#fff;border-radius:14px;padding:18px;margin:12px 0;box-shadow:0 2px 10px #0001}button{background:#1463d8;color:#fff;border:0;padding:10px 18px;border-radius:8px}input,select{padding:9px;margin:4px;border:1px solid #ccc;border-radius:8px}.price{color:#1463d8;font-weight:bold}"

def render(budget, category, needs, keyword=""):
    if keyword:
        products = [(None, p) for p in search(keyword)]
        heading = f"Search results for {html.escape(keyword)}"
    else:
        products = recommend(budget, category, needs, limit=8)
        heading = "Recommended for you"
    options = "".join(f'<option {"selected" if c==category else ""}>{c}</option>' for c in CATEGORIES)
    cards = ""
    for score, p in products:
        why = explain(p, budget, needs) if score is not None else ""
        cards += (f'<div class="card"><h3>{html.escape(p.name)}</h3>'
                  f'<p class="price">AED {p.price:.0f}</p><p>Rating {p.rating}/5 - {p.category} - {html.escape(p.brand)}</p>'
                  f'<p>Features: {html.escape(", ".join(p.features))}</p><p>{html.escape(why)}</p></div>')
    return (f"<!doctype html><html><head><title>BudgetWise AI</title><style>{CSS}</style></head><body>"
            "<h1>BudgetWise AI</h1><p>Smart shopping assistant: recommendations within your budget.</p>"
            f'<form><input name="budget" type="number" value="{int(budget)}">'
            f'<select name="category"><option value="">Any category</option>{options}</select>'
            f'<input name="needs" placeholder="bluetooth,battery" value="{html.escape(",".join(needs))}">'
            f'<input name="q" placeholder="Search products" value="{html.escape(keyword)}">'
            "<button>Recommend</button></form>"
            f"<h2>{heading}</h2>{cards or '<p>No products fit.</p>'}</body></html>")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path); q = parse_qs(parsed.query)
        budget = float(q.get("budget", [500])[0] or 500)
        category = q.get("category", [""])[0] or None
        needs = [n.strip() for n in q.get("needs", [""])[0].split(",") if n.strip()]
        if parsed.path == "/api/recommend":
            data = [{"score": s, **p.to_dict()} for s, p in recommend(budget, category, needs, limit=8)]
            body, ctype = json.dumps(data).encode(), "application/json"
        elif parsed.path == "/api/catalog":
            body, ctype = json.dumps([p.to_dict() for p in CATALOG]).encode(), "application/json"
        else:
            body, ctype = render(budget, category, needs, q.get("q", [""])[0]).encode(), "text/html"
        self.send_response(200); self.send_header("Content-Type", ctype); self.end_headers()
        self.wfile.write(body)
    def log_message(self, *args): pass

if __name__ == "__main__":
    print("BudgetWise AI running at http://localhost:8000")
    HTTPServer(("localhost", 8000), Handler).serve_forever()
