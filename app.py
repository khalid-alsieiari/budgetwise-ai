"""BudgetWise AI web app (Python standard library only).
Run: python app.py  ->  http://localhost:8000
"""
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
from budgetwise import recommend, CATALOG

PAGE = """<!doctype html><html><head><title>BudgetWise AI</title>
<style>body{{font-family:Arial;max-width:800px;margin:40px auto;padding:20px;background:#f6f8fb}}
.card{{background:white;border-radius:14px;padding:18px;margin:12px 0;box-shadow:0 2px 10px #0001}}
button{{background:#1463d8;color:white;border:0;padding:10px 18px;border-radius:8px}}
input,select{{padding:9px;margin:4px;border:1px solid #ccc;border-radius:8px}}</style></head>
<body><h1>BudgetWise AI</h1><p>Smart shopping assistant: tell us your budget and needs, we recommend products that fit.</p>
<form><input name="budget" type="number" placeholder="Budget AED" value="{budget}">
<select name="category"><option value="">Any category</option><option>electronics</option><option>accessories</option><option>fashion</option><option>home</option></select>
<input name="needs" placeholder="Needs: bluetooth,battery" value="{needs}"><button>Recommend</button></form>
{results}</body></html>"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        q = parse_qs(urlparse(self.path).query)
        budget = float(q.get("budget", [500])[0] or 500)
        category = q.get("category", [""])[0] or None
        needs = [n.strip() for n in q.get("needs", [""])[0].split(",") if n.strip()]
        cards = "".join(
            f'<div class="card"><h3>{p.name}</h3><p>AED {p.price:.0f} · ★ {p.rating} · {p.category}</p>'
            f'<p>Features: {", ".join(p.features)}</p><p>Match score: {s}</p></div>'
            for s, p in recommend(budget, category, needs, limit=6))
        body = PAGE.format(budget=int(budget), needs=",".join(needs), results=cards or "<p>No products fit this budget.</p>")
        self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
        self.wfile.write(body.encode())

if __name__ == "__main__":
    print("BudgetWise AI running at http://localhost:8000")
    HTTPServer(("localhost", 8000), Handler).serve_forever()
