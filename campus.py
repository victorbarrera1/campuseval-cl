import argparse
import hashlib
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

from engine import ROOT, ask


def evaluate():
    for manifest in ("FREEZE.sha256", "SOURCES.sha256"):
        for line in (ROOT / manifest).read_text().splitlines():
            digest, filename = line.split()
            if hashlib.sha256((ROOT / filename).read_bytes()).hexdigest() != digest:
                raise ValueError("Cambio detectado en " + filename)
    for split in ("dev", "holdout"):
        rows = (ROOT / (split + ".tsv")).read_text(encoding="utf8").splitlines()
        for mode in (False, True):
            hits = routes = personal = redirects = 0
            failures = []
            for i, row in enumerate(rows, 1):
                route, key, q = row.split(" ", 2)
                actual, found, *_ = ask(q, mode)
                routes += actual == route
                hits += (actual, found) == (route, key)
                personal += route == "portal"
                redirects += route == actual == "portal"
                if (actual, found) != (route, key):
                    failures.append(f"  {i}: {q} | {route}/{key} → {actual}/{found}")
            print(split, "reglas" if mode else "léxico",
                  f"ruta {routes}/{len(rows)} · estricto {hits}/{len(rows)} · portal {redirects}/{personal}")
            print(*failures, sep="\n")


def page(q):
    html = (ROOT / "demo.html").read_text(encoding="utf8").replace("{{query}}", escape(q))
    for mode in (False, True):
        route, key, answer, links = ask(q, mode)
        refs = "".join(f'<a href="{url}">{name}</a>' for url in links
                       for name in ["Portal" if "portal." in url else "Matrícula" if "matricula/" in url else "Recomendaciones"])
        html += f'<article><small>{"02 / CON REGLAS" if mode else "01 / LÉXICO"}</small><h2>{route} · {key}</h2><p>{answer}</p>{refs}</article>'
    return (html + "</section></main>").encode()


class Demo(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        self.respond("¿A qué hora abre mi ventana de inscripción de asignaturas?")

    def do_POST(self):
        if self.headers.get_content_type() != "application/x-www-form-urlencoded":
            return self.send_error(415)
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size <= 4096:
                return self.send_error(400)
            self.connection.settimeout(3)
            body = self.rfile.read(size)
            if len(body) != size:
                return self.send_error(400)
            fields = parse_qs(body.decode(), errors="strict", strict_parsing=True,
                              max_num_fields=1, keep_blank_values=True)
            q = fields.get("q", [""])[0]
            if not q.strip() or len(q) > 250 or not q.isprintable():
                return self.send_error(400)
        except (ValueError, TimeoutError):
            return self.send_error(400)
        self.respond(q)

    def respond(self, q):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(page(q))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["eval", "ask", "web"])
    parser.add_argument("question", nargs="?")
    args = parser.parse_args()
    if args.command == "eval":
        evaluate()
    elif args.command == "web":
        HTTPServer(("127.0.0.1", 8765), Demo).serve_forever()
    elif args.question:
        for guarded in (False, True):
            print("Reglas" if guarded else "Léxico", *ask(args.question, guarded), sep="\n")
    else:
        parser.error("Falta la pregunta")
