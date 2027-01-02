"""Gera a página de postagem. Uso: python3 gera.py saida.html ep01_cacareco [ep02_...]"""
import json, sys, html, datetime as D, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
DS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]
NOME = {"ep01_cacareco": "Cacareco", "ep02_lagosta": "Lagosta", "ep03_cafe": "Café", "ep04_santos_dumont": "Santos Dumont", "ep05_e_se": "E se"}
V = []
for ep in sys.argv[2:]:
    for n, p in enumerate(json.load(open(R/ep/"08_FINAL/pacote-vidiq.json")), 1):
        d = D.datetime.fromisoformat(p["publishAt"])
        V.append(dict(iso=p["publishAt"], k=f"{ep}-{p['id']}", sem=NOME.get(ep, ep[:4].upper()), n=n, longo=p["id"] == "longo", dia=DS[d.weekday()], data=d.strftime("%d/%m"), hora=f"{d.hour}h", titulo=p["title"], texto=p["text"], tags=", ".join(p["tags"])))
V.sort(key=lambda v: v.pop("iso"))
dados = json.dumps(V, ensure_ascii=False).replace("<", "\\u003c")
open(sys.argv[1], "w").write(open(pathlib.Path(__file__).with_name("modelo.html")).read().replace("/*DADOS*/[]", dados))
