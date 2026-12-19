"""Gera o storyboard final (MD + XLSX) a partir da montagem real (tempos depois do render).
Uso: python3 storyboard_from_edit.py <episodio_dir> [montagem_1920x1080.json]"""
import sys, os, json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

def mmss(t): return f"{int(t//60)}:{t%60:04.1f}"
MOV = {"zoom_in": "zoom in lento", "zoom_out": "zoom out lento", "pan_left": "pan para a esquerda", "pan_right": "pan para a direita",
       "pan_up": "pan para cima", "pan_down": "pan para baixo", "hold": "quase parado (pausa)", "parallax": "parallax em 2 camadas", "frames": "número animado (contador)"}

def main(ep, mont="montagem_1920x1080.json"):
    shots = json.load(open(os.path.join(ep, "06_EDITING", mont)))
    T = json.load(open(os.path.join(ep, "03_AUDIO", "timing.json"))); sent = {(x["para"], x["sent"]): x["text"] for x in T["sentences"]}
    rows = []
    for i, s in enumerate(shots, 1):
        m = s.get("motion", ""); mv = MOV.get(m, ("aproxima em detalhe " if m.startswith("push") else "começa no detalhe e recua ") + m.split(":")[-1] if ":" in m else m)
        img = s.get("fg") or s.get("img", ""); narr = "(cartão de capítulo — pausa na voz)" if "insert" in s else sent.get(tuple(s["at"]), "")
        rows.append([i, mmss(s["_start"]), f'{s["_dur"]:.1f}s', narr, os.path.basename(img).rsplit(".", 1)[0], mv, s.get("trans", "cut"), s.get("sfx", "—"), s.get("why", "")])
    hdr = ["#", "Início", "Duração", "Narração", "Imagem/cena", "Movimento", "Transição de entrada", "Efeito sonoro", "Justificativa"]
    out = os.path.join(ep, "05_STORYBOARD")
    os.makedirs(out, exist_ok=True); tag = mont.replace("montagem_", "").replace(".json", "")
    with open(os.path.join(out, f"storyboard_{tag}.md"), "w") as f:
        f.write(f"# Storyboard final ({tag}) — tempos reais da montagem\n\n| " + " | ".join(hdr) + " |\n|" + "---|" * len(hdr) + "\n")
        for r in rows: f.write("| " + " | ".join(str(x).replace("|", "/") for x in r) + " |\n")
    wb = Workbook(); ws = wb.active; ws.title = "Storyboard"
    for j, h in enumerate(hdr, 1):
        c = ws.cell(1, j, h); c.font = Font(name="Arial", bold=True, color="F4F1EA"); c.fill = PatternFill("solid", fgColor="101827")
    for i, r in enumerate(rows, 2):
        for j, v in enumerate(r, 1):
            c = ws.cell(i, j, v); c.font = Font(name="Arial", size=10); c.alignment = Alignment(wrap_text=True, vertical="top")
    for L, w in zip("ABCDEFGHI", [5, 8, 9, 60, 28, 26, 14, 12, 50]): ws.column_dimensions[L].width = w
    ws.freeze_panes = "B2"; wb.save(os.path.join(out, f"storyboard_{tag}.xlsx"))
    print("ok", len(rows))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "montagem_1920x1080.json")
