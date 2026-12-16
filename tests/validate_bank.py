import json
from pathlib import Path

data = json.loads((Path(__file__).parents[1] / "data" / "questions-cr.json").read_text(encoding="utf-8"))
qs = data["questions"]
assert len(qs) == 209
assert len({q["id"] for q in qs}) == len(qs)
for q in qs:
    assert len(q["options"]) == 4, q["id"]
    assert sum(o["correct"] for o in q["options"]) == 1, q["id"]
    assert q["question"] and q["explanation"], q["id"]
print(f"OK — {len(qs)} questions, 4 options et une seule bonne réponse par question.")
