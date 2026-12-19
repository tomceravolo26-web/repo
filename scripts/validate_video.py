"""Controle de qualidade automático de um MP4.
Uso: python3 validate_video.py <video.mp4> <w> <h> <saida_dir> [--frames N]
Checa: resolução, fps, duração, codec, quadros pretos, quadros congelados, loudness integrado,
pico real (clipping), silêncios longos, e extrai uma folha de contato com N quadros para inspeção visual."""
import sys, os, re, json, subprocess

def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)

def main(v, W, H, outd, nframes=24):
    os.makedirs(outd, exist_ok=True); rep = {"arquivo": os.path.basename(v)}; problemas = []
    pr = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", v]).stdout)
    vs = next(s for s in pr["streams"] if s["codec_type"] == "video"); au = [s for s in pr["streams"] if s["codec_type"] == "audio"]
    num, den = map(int, vs["r_frame_rate"].split("/")); fps = num / den; dur = float(pr["format"]["duration"])
    rep.update({"resolucao": f'{vs["width"]}x{vs["height"]}', "fps": round(fps, 2), "duracao_s": round(dur, 2), "codec_video": vs["codec_name"],
                "audio": au[0]["codec_name"] if au else None, "tamanho_MB": round(int(pr["format"]["size"]) / 1e6, 1)})
    if (vs["width"], vs["height"]) != (W, H): problemas.append("resolução diferente do alvo")
    if abs(fps - 30) > 0.1: problemas.append("fps diferente de 30")
    if not au: problemas.append("sem áudio")
    bl = run(["ffmpeg", "-i", v, "-vf", "blackdetect=d=0.5:pix_th=0.06", "-an", "-f", "null", "-"]).stderr
    rep["trechos_pretos"] = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", bl)
    if rep["trechos_pretos"]: problemas.append(f"{len(rep['trechos_pretos'])} trecho(s) preto(s) > 0,5 s")
    fz = run(["ffmpeg", "-i", v, "-vf", "freezedetect=n=0.0008:d=3", "-an", "-f", "null", "-"]).stderr
    rep["trechos_congelados_3s"] = re.findall(r"freeze_start: ([\d.]+)", fz)
    if rep["trechos_congelados_3s"]: problemas.append(f"{len(rep['trechos_congelados_3s'])} trecho(s) sem movimento por 3 s ou mais")
    if au:
        eb = run(["ffmpeg", "-i", v, "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"]).stderr
        I = re.findall(r"I:\s+(-?[\d.]+) LUFS", eb); TP = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", eb)
        rep["loudness_LUFS"] = float(I[-1]) if I else None; rep["pico_real_dBTP"] = float(TP[-1]) if TP else None
        if rep["loudness_LUFS"] is not None and not (-16 <= rep["loudness_LUFS"] <= -12): problemas.append("loudness fora de -16..-12 LUFS")
        if rep["pico_real_dBTP"] is not None and rep["pico_real_dBTP"] > -0.5: problemas.append("risco de clipping (pico > -0,5 dBTP)")
        si = run(["ffmpeg", "-i", v, "-af", "silencedetect=n=-45dB:d=2.5", "-vn", "-f", "null", "-"]).stderr
        rep["silencios_2_5s"] = re.findall(r"silence_start: ([\d.]+)", si)
        if rep["silencios_2_5s"]: problemas.append(f"{len(rep['silencios_2_5s'])} silêncio(s) acidental(is) > 2,5 s")
    # folha de contato
    imgs = []
    for i in range(nframes):
        tt = dur * (i + 0.5) / nframes; p = os.path.join(outd, f"q{i:02d}.jpg")
        run(["ffmpeg", "-y", "-v", "error", "-ss", f"{tt:.2f}", "-i", v, "-frames:v", "1", "-vf", "scale=480:-1", p]); imgs.append(p)
    cols = 6 if W > H else 8
    run(["ffmpeg", "-y", "-v", "error"] + sum([["-i", p] for p in imgs], []) + ["-filter_complex",
         "".join(f"[{i}]" for i in range(len(imgs))) + f"xstack=inputs={len(imgs)}:layout=" + "|".join(
             f"{(i % cols)}_{(i // cols)}".replace("_", "_") for i in range(len(imgs))).replace("|", "|"), "-frames:v", "1", "/dev/null"])
    try:
        from PIL import Image
        ims = [Image.open(p) for p in imgs]; w, h = ims[0].size; rows = (len(ims) + cols - 1) // cols
        sheet = Image.new("RGB", (w * cols, h * rows), "white")
        for i, im in enumerate(ims): sheet.paste(im, ((i % cols) * w, (i // cols) * h))
        sheet.save(os.path.join(outd, "folha-de-contato.jpg"), quality=85)
        for p in imgs: os.remove(p)
    except Exception as e: problemas.append(f"folha de contato falhou: {e}")
    rep["problemas"] = problemas; rep["aprovado_tecnico"] = not problemas
    json.dump(rep, open(os.path.join(outd, "qc_tecnico.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(rep, ensure_ascii=False))

if __name__ == "__main__":
    a = sys.argv
    main(a[1], int(a[2]), int(a[3]), a[4], int(a[a.index("--frames") + 1]) if "--frames" in a else 24)
