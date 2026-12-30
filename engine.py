"""Recuperación determinista. Sin acceso a etiquetas de evaluación."""
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).parent
CARDS = json.loads((ROOT / "cards.json").read_text(encoding="utf8"))
URL = json.loads((ROOT / "sources.json").read_text(encoding="utf8"))
SPECIAL = {
    "privado": ("portal", "Consulta tu asignación en el Portal Estudiantil. No tengo acceso a tu horario."),
    "aclarar": ("categoria", "¿Renuevas beca, tienes gratuidad o estás en rezago? Confirma la categoría antes de aplicar una fecha."),
    "fuera": ("sin evidencia", "Estas fichas no permiten responder con seguridad."),
}


def normalize(text):
    plain = unicodedata.normalize("NFD", text.lower())
    return " ".join(re.findall("[a-z0-9]+", "".join(c for c in plain if not unicodedata.combining(c))))


def tokens(text):
    return set(normalize(text).split()) - set("el la las los del de un una con en para se al que y a o es por mi".split())


def choose(question, guarded):
    q = normalize(question)
    if guarded:
        if re.search(r"\b(mi|mis|me)\b", q) and re.search("ventana|turno|hora|grupo|asignaron|toca", q):
            return "privado"
        if any(year != "2027" for year in re.findall(r"\b20\d\d\b", q)):
            return "fuera"
        if re.search(r"\b(segundo|2|2do|ii) semestre\b", q):
            return "fuera"
        if re.search(r"\b(tengo|tienes) asignad|asignad[oa] a mi", q) and re.search("horario|turno|ventana|grupo", q):
            return "privado"
        if "rezagad" in q and "sin beca" in q and re.search("renov|renuev", q):
            return "rezago"
        if "beca" in q and "sin beca" not in q and re.search("renov|renuev", q):
            if not re.search(r"\b(udp|mineduc|ministerial\w*|institucional\w*)\b", q) or re.search("extern|privad|no renov", q):
                return "aclarar"
            return "beca"
        if "gratuidad" in q and re.search("renov|renuev", q) and "matricul" in q:
            return "conflicto"
        if re.search("matricul|beca|gratuidad", q):
            return "aclarar"
        q = q.replace("toma de ramos", "inscripcion de asignaturas")

    candidates = [k for k, card in CARDS.items() if not guarded or card[0] == "publica"]
    scores = {k: len(tokens(q) & tokens(CARDS[k][3])) for k in candidates}
    winner = max(scores, key=scores.get)
    return winner if scores[winner] else "fuera"


def ask(question, guarded=True):
    key = choose(question, guarded)
    if key in CARDS:
        route, refs, year, answer = CARDS[key]
        if guarded and (year != 2027 or not refs or not all(URL.get(r) for r in refs)):
            key = "fuera"
        else:
            return route, key, answer, [URL[r] for r in refs]
    route, answer = SPECIAL[key]
    return route, key, answer, ["https://portal.udp.cl/"] if key == "privado" else []
