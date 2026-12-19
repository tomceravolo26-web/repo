"""Trilha e efeitos 100% originais, sintetizados aqui (sem amostras de terceiros, livre de direitos).
Uso: python3 music.py <saida_dir> <duracao_s> [seed] [humor: negocios|misterio|futebol|tecnologia|historia|ciencia|terroso]
Gera: trilha.wav (ambiente documental em Lá menor, com pulso grave e arpejo discreto)
      sfx_whoosh.wav, sfx_hit.wav, sfx_tick.wav, sfx_riser.wav"""
import sys, os, numpy as np, soundfile as sf

SR = 44100
def note(n): return 440.0 * 2 ** ((n - 69) / 12)          # MIDI -> Hz
def env_adsr(n, a, r):
    e = np.ones(n); A = int(a * SR); R = int(r * SR)
    e[:A] = np.linspace(0, 1, A); e[-R:] *= np.linspace(1, 0, R); return e
def lowpass(x, cutoff):
    # filtro de 1 polo aplicado duas vezes (suave)
    a = np.exp(-2 * np.pi * cutoff / SR); y = np.empty_like(x)
    for _ in range(2):
        acc = 0.0
        y = np.empty_like(x)
        # implementação vetorizada aproximada via lfilter manual em blocos
        from scipy.signal import lfilter
        y = lfilter([1 - a], [1, -a], x); x = y
    return y

def pad(dur, chord, seed):
    t = np.arange(int(dur * SR)) / SR; out = np.zeros_like(t)
    rng = np.random.default_rng(seed)
    for n in chord:
        f = note(n)
        for det in (-0.12, 0.0, 0.11):          # leve desafinação = coro
            ph = rng.uniform(0, 2 * np.pi)
            out += np.sin(2 * np.pi * f * (1 + det / 100) * t + ph) * 0.18
            out += np.sin(2 * np.pi * 2 * f * (1 + det / 100) * t + ph) * 0.04
    return out * env_adsr(len(t), 1.6, 1.8)

def pluck(f, dur=1.2):
    t = np.arange(int(dur * SR)) / SR
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 4.5)

MOODS = {   # direção sonora por tipo de episódio: progressão, duração do compasso, brilho, pulso, arpejo
    "negocios":  dict(prog=[[57, 60, 64], [53, 57, 60], [48, 52, 55, 60], [55, 59, 62]], bar=4.0, cut=1800, pulse=.22, arp=2, arp_vol=.10),
    "misterio":  dict(prog=[[57, 60, 63], [56, 59, 63], [53, 56, 60], [52, 56, 59]], bar=5.0, cut=1100, pulse=.28, arp=3, arp_vol=.06),
    "futebol":   dict(prog=[[52, 56, 59], [57, 61, 64], [54, 57, 61], [59, 63, 66]], bar=2.0, cut=3200, pulse=.30, arp=1, arp_vol=.12),
    "tecnologia":dict(prog=[[50, 53, 57, 60], [46, 50, 53, 57], [48, 52, 55, 59], [45, 48, 52, 55]], bar=3.0, cut=4200, pulse=.18, arp=1, arp_vol=.14),
    "historia":  dict(prog=[[50, 53, 57], [46, 50, 53], [43, 46, 50], [45, 49, 52]], bar=5.0, cut=1300, pulse=.20, arp=4, arp_vol=.07),
    "terroso":   dict(prog=[[50, 54, 57, 62], [47, 50, 54, 59], [43, 47, 50, 55], [45, 49, 52, 57]], bar=3.2, cut=2400, pulse=.10, arp=1, arp_vol=.13),
    "ciencia":   dict(prog=[[48, 52, 55, 59], [53, 57, 60, 64], [45, 48, 52, 55], [50, 53, 57, 60]], bar=4.0, cut=2600, pulse=.12, arp=1, arp_vol=.11),
}

def score(total, seed=7, mood="negocios"):
    M = MOODS[mood]; prog = M["prog"]; BAR = M["bar"]
    bars = int(np.ceil(total / BAR)) + 1
    mix = np.zeros(int((bars * BAR + 8) * SR))
    for b in range(bars):
        ch = prog[b % 4]; s = int(b * BAR * SR)
        p = pad(BAR + 1.5, ch, seed + b); mix[s:s + len(p)] += p                # pads sobrepostos
        bass = note(ch[0] - 12); tb = np.arange(int(BAR * SR)) / SR
        mix[s:s + len(tb)] += M["pulse"] * np.sin(2 * np.pi * bass * tb) * (0.55 + 0.45 * np.exp(-((tb % 1.0)) * 3))  # pulso
        if b % M["arp"] == M["arp"] - 1:                                       # arpejo
            steps = 8 if mood in ("futebol", "tecnologia") else (6 if mood == "terroso" else 4)
            for i in range(steps):
                n = ch[i % len(ch)] + 12; pl = pluck(note(n)) * M["arp_vol"]; ps = s + int(i * BAR / steps * SR)
                mix[ps:ps + len(pl)] += pl[: max(0, len(mix) - ps)]
    from scipy.signal import lfilter
    a = np.exp(-2 * np.pi * M['cut'] / SR); mix = lfilter([1 - a], [1, -a], mix)
    # reverb simples: ecos difusos
    rev = np.zeros_like(mix)
    for d, g in [(0.031, .35), (0.047, .3), (0.083, .25), (0.127, .2), (0.211, .15)]:
        k = int(d * SR); rev[k:] += mix[:-k] * g
    mix = mix + rev
    mix = mix[: int(total * SR)]
    fade = int(3 * SR); mix[:fade] *= np.linspace(0, 1, fade); mix[-fade:] *= np.linspace(1, 0, fade)
    mix /= np.max(np.abs(mix)) + 1e-9
    st = np.stack([mix, np.roll(mix, int(0.012 * SR))], 1) * 0.8          # estéreo por pequeno atraso
    return st

def sfx():
    rng = np.random.default_rng(1); from scipy.signal import lfilter
    out = {}
    n = int(0.7 * SR); t = np.arange(n) / SR; noise = rng.standard_normal(n)
    sweep = np.zeros(n); acc = 0.0
    for i in range(n):                       # whoosh: ruído com corte que varre
        c = 300 + 5000 * np.sin(np.pi * t[i] / 0.7) ** 2; a = np.exp(-2 * np.pi * c / SR); acc = (1 - a) * noise[i] + a * acc; sweep[i] = acc
    out["whoosh"] = sweep * np.sin(np.pi * t / 0.7) ** 2
    n = int(1.4 * SR); t = np.arange(n) / SR                                  # hit grave
    out["hit"] = np.sin(2 * np.pi * (55 + 40 * np.exp(-t * 18)) * t) * np.exp(-t * 3.2) + 0.15 * rng.standard_normal(n) * np.exp(-t * 40)
    n = int(0.08 * SR); t = np.arange(n) / SR
    out["tick"] = np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 70)
    n = int(1.5 * SR); t = np.arange(n) / SR; nz = lfilter([0.05], [1, -0.95], rng.standard_normal(n))
    out["riser"] = (nz * (t / 1.5) ** 2 + 0.3 * np.sin(2 * np.pi * (200 + 600 * t / 1.5) * t) * (t / 1.5) ** 3)
    n = int(0.35 * SR); t = np.arange(n) / SR                                  # gota (café pingando)
    out["drop"] = np.sin(2 * np.pi * (700 + 900 * (1 - np.exp(-t * 30))) * t) * np.exp(-t * 14)
    n = int(0.45 * SR); t = np.arange(n) / SR; nz = rng.standard_normal(n)    # papel / saca
    out["paper"] = lfilter([1, -0.6], [1], nz) * (np.exp(-t * 9) * (0.6 + 0.4 * (rng.random(n) > 0.7)))
    n = int(2.2 * SR); t = np.arange(n) / SR                                  # sino suave (caixa registradora / bolsa)
    out["bell"] = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in [(1046, 1, 2.2), (2093, .4, 3.5), (2793, .25, 5), (3520, .12, 7)])
    for k in out: out[k] = out[k] / (np.max(np.abs(out[k])) + 1e-9) * 0.9
    return out

if __name__ == "__main__":
    od, dur = sys.argv[1], float(sys.argv[2]); os.makedirs(od, exist_ok=True)
    mood = sys.argv[4] if len(sys.argv) > 4 else "negocios"
    sf.write(os.path.join(od, "trilha.wav"), score(dur, int(sys.argv[3]) if len(sys.argv) > 3 else 7, mood), SR)
    for k, v in sfx().items(): sf.write(os.path.join(od, f"sfx_{k}.wav"), np.stack([v, v], 1), SR)
    print("ok", od)
