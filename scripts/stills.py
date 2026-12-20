"""Prévia rápida: 1 quadro por cena (perto do fim de cada cena, com tudo já desenhado) numa folha de contato.
Uso: python3 stills.py <ep> <spec.py> <saida.jpg> [frac=0.92] [--audio 03_AUDIO/longo]"""
import sys, os, json, importlib.util, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ep, specp, outp = sys.argv[1:4]; frac = float(sys.argv[4]) if len(sys.argv) > 4 and not sys.argv[4].startswith("--") else .92
import render_v5 as r, cine
sp = importlib.util.spec_from_file_location("spec", specp); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
adir = getattr(m, "SUBS", {}).get("audio_dir", "03_AUDIO")
T = json.load(open(os.path.join(ep, adir, "timing.json")))
sc, *_ = r.timeline(json.loads(json.dumps(m.scenes)), T, T["total"])
tiles = []
for s in sc:
    for L in s.get("layers", []):
        if "counter" in L and isinstance(L["counter"]["fmt"], str): L["counter"]["fmt"] = eval(L["counter"]["fmt"])
    S = cine.Scene(s, ep); t = s["dur"] * frac
    im = S.frame(t, int(t * 30)); h, w = im.shape[:2]; im = cv2.resize(im, (w // 4, h // 4))
    cv2.putText(im, s["id"][:28], (6, 18), cv2.FONT_HERSHEY_SIMPLEX, .45, (0, 255, 255), 1, cv2.LINE_AA); tiles.append(im)
cols = 6 if tiles[0].shape[1] > tiles[0].shape[0] else 8
while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
cv2.imwrite(outp, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85]); print("ok", len(sc))
