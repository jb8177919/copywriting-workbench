#!/usr/bin/env python3
"""把 pending_shampoo.json 里的项目合并进 promo.json（推送到 main 时自动执行，用后删除）。"""
import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
promo_p = os.path.join(BASE, "promo.json")
pend_p = os.path.join(BASE, "pending_shampoo.json")

if not os.path.exists(pend_p):
    print("no pending file, skip")
    raise SystemExit(0)

d = json.load(open(promo_p, encoding="utf-8"))
pend = json.load(open(pend_p, encoding="utf-8"))

ids = [p["id"] for p in pend["projects"]]
d["projects"] = [p for p in d["projects"] if p.get("id") not in ids]
for p in pend["projects"]:
    d["projects"].append(p)
d["updatedAt"] = pend["updatedAt"]

out = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
open(promo_p, "w", encoding="utf-8").write(out)
print("merged", ids, "projects now", len(d["projects"]), "bytes", len(out.encode()))
