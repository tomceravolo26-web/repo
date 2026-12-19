"""Orquestrador da fábrica: produz um episódio de ponta a ponta a partir da pasta dele.
Uso: python3 produce_episode.py EP001-MCDONALDS [--etapas tts,musica,visuais,spec,render,shorts,qc] [--voz pf_dora] [--vel 1.0]

Pré-requisitos por episódio (feitos pelo Claude com a Skill youtube-channel-producer):
  01_RESEARCH/  pesquisa com fontes          02_SCRIPT/narracao-final-revisada.txt
  04_VISUALS/   cenas SVG (+ visuals.py opcional)   06_EDITING/make_spec.py (decupagem) e, opcional, make_shorts.py
Saídas: 03_AUDIO (narração, trilha, efeitos) · 08_FINAL (MP4, SRT, metadados) · 08_FINAL/QC (relatório técnico + folha de contato)"""
import os, sys, subprocess, json, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
FACT = os.path.dirname(HERE)

def step(name, cmd, cwd=None):
    print(f"\n=== {name} ===", flush=True); t = datetime.datetime.now()
    r = subprocess.run(cmd, cwd=cwd or HERE)
    if r.returncode: raise SystemExit(f"Falhou em: {name}")
    return (datetime.datetime.now() - t).seconds

def log(ep, msg):
    with open(os.path.join(FACT, "progress.md"), "a") as f:
        f.write(f"- {datetime.datetime.now():%Y-%m-%d %H:%M} · {ep} · {msg}\n")

def main():
    a = sys.argv; ep = a[1]; E = os.path.join(FACT, "episodes", ep)
    etapas = (a[a.index("--etapas") + 1] if "--etapas" in a else "tts,musica,visuais,spec,render,shorts,qc").split(",")
    voz = a[a.index("--voz") + 1] if "--voz" in a else "pf_dora"; vel = a[a.index("--vel") + 1] if "--vel" in a else "1.0"
    if "tts" in etapas:
        step("Narração (Kokoro, local)", ["python3", "tts.py", f"{E}/02_SCRIPT/narracao-final-revisada.txt", f"{E}/03_AUDIO", voz, vel])
    if "musica" in etapas:
        tot = json.load(open(f"{E}/03_AUDIO/timing.json"))["total"] + 20
        step("Trilha e efeitos originais", ["python3", "music.py", f"{E}/03_AUDIO", str(tot), str(abs(hash(ep)) % 97)])
    if "visuais" in etapas and os.path.exists(f"{E}/04_VISUALS/visuals.py"):
        step("Visuais do episódio", ["python3", f"{E}/04_VISUALS/visuals.py"])
    if "spec" in etapas:
        step("Decupagem (edit_spec)", ["python3", "make_spec.py"], cwd=f"{E}/06_EDITING")
        if os.path.exists(f"{E}/06_EDITING/make_shorts.py"): step("Decupagem dos Shorts", ["python3", "make_shorts.py"], cwd=f"{E}/06_EDITING")
    spec = json.load(open(f"{E}/06_EDITING/edit_spec.json")); out = os.path.join(E, spec["out"] + ".mp4")
    if "render" in etapas:
        step("Renderização do vídeo longo", ["python3", "render_video.py", E])
    if "shorts" in etapas:
        for f in sorted(os.listdir(f"{E}/06_EDITING")):
            if f.startswith("short") and f.endswith("_spec.json"):
                step(f"Short {f}", ["python3", "render_video.py", E, f"06_EDITING/{f}"])
    if "qc" in etapas:
        step("Controle de qualidade técnico", ["python3", "validate_video.py", out, str(spec["w"]), str(spec["h"]), f"{E}/08_FINAL/QC", "--frames", "36"])
    log(ep, "pipeline executado: " + ",".join(etapas))

if __name__ == "__main__":
    main()
