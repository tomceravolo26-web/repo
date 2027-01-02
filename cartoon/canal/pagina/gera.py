"""Gera a página de postagem. Uso: python3 gera.py saida.html ep01_cacareco [ep02_...]"""
import json, sys, html, datetime as D, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
DS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]
NOME = {"ep01_cacareco": "Cacareco", "ep02_lagosta": "Lagosta", "ep03_cafe": "Café", "ep04_santos_dumont": "Santos Dumont", "ep05_e_se": "E se"}
NOVO = {("ep02_lagosta", "short01"): "NOVO_lagosta_short1", ("ep03_cafe", "short07"): "NOVO_cafe_short7", ("ep05_e_se", "short01"): "PILOTO_E-se_1-bilhao"}


def arquivo(ep, i):
    """Como achar o MP4 já enviado: a data no nome dos antigos não vale mais, o número vale."""
    k = "LONGO" if i == "longo" else "short" + str(int(i[5:]))
    if (ep, i) in NOVO: return f"o que começa com {NOVO[ep, i]}"
    return f"o que começa com E-se-{int(i[5:])}" if ep == "ep05_e_se" else f"{NOME.get(ep, ep)}, o que termina em {k}"


V = []
for ep in sys.argv[2:]:
    for n, p in enumerate(json.load(open(R/ep/"08_FINAL/pacote-vidiq.json")), 1):
        d = D.datetime.fromisoformat(p["publishAt"])
        V.append(dict(iso=p["publishAt"], k=f"{ep}-{p['id']}", sem=NOME.get(ep, ep[:4].upper()), n=n, longo=p["id"] == "longo", dia=DS[d.weekday()], data=d.strftime("%d/%m"), hora=f"{d.hour}h", arq=arquivo(ep, p["id"]), titulo=p["title"], texto=p["text"], tags=", ".join(p["tags"])))
V.sort(key=lambda v: v.pop("iso"))
dados = json.dumps(V, ensure_ascii=False).replace("<", "\\u003c")
open(sys.argv[1], "w").write(open(pathlib.Path(__file__).with_name("modelo.html")).read().replace("/*DADOS*/[]", dados))
