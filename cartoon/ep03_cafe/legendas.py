"""Gera os .srt em 08_FINAL a partir do timing da narração."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); ts = lambda t: "%02d:%02d:%02d,%03d" % (t // 3600, t // 60 % 60, t % 60, round(t % 1 * 1000) % 1000)
for n in ["longo"] + [f"short{k:02d}" for k in range(1, 8)]:
    out = []
    for q in json.load(open(f"{H}/filme/{n}/audio/timing.json"))["sentences"]:
        w, tot = q["text"].split(), len(q["text"]); m = -(-tot // 64); P = [[]]
        for x in w:
            if len(P) < m and len(" ".join(P[-1])) >= tot / m - len(x) / 2: P.append([])
            P[-1].append(x)
        P = [" ".join(p) for p in P]; L = sum(map(len, P)); a = q["start"]
        for p in P: b = a + (q["end"] - q["start"]) * len(p) / L; out.append((a, b, p)); a = b
    f = f"{H}/08_FINAL/" + ("longo.srt" if n == "longo" else f"shorts/{n}.srt"); open(f, "w").write("\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{p}\n" for i, (a, b, p) in enumerate(out, 1))); print(n, len(out))
