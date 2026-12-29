"""Voz + efeitos sintetizados + trilha baixa com ducking. Gera filme/audio/mix.wav."""
import sys, os
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, sosfilt, butter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, HERE + "/../../scripts")
import music, filme as F
from sons import *
n = int(F.DUR * sr); x = np.zeros(n)


def put(s, t, g):
    i = int(t * sr); s = s[max(0, -i):]; i = max(i, 0); s = s[:max(0, n - i)]; x[i:i + len(s)] += g * s


# cena 1 (os mesmos acontecimentos do teste)
for c in F.teste.CUTS[:4] + F.CUTS: put(whoosh(), c - .17, .17)
E = [(1.5, thud(160), .06), (1.72, thud(160), .06), (2.9, thud(110), .16), (3.05, paper(), .14), (F.teste.T_OPEN, paper(), .24), (F.teste.T_SHOCK, sting(), .13), (F.teste.T_SHOCK, thud(60), .3), (9.08, thud(55), .3), (9.16, bell(), .11)]
E += [(p[0] + .1, thud(85 + 9 * k), .2) for k, p in enumerate(F.teste.PILES)]
E += [(12.12, bell(1760), .09), (12.72, motor(3.7), .07), (13.3, buzina(), .06), (15.9, bell(1760), .07), (16.45, povo(3.3), .10), (18.62, sting()[::1] * 0 + povo(.8), .16), (18.64, bell(), .13), (20.75, boing(200), .13), (22.0, bell(2093), .06)]
E += [(24.45, paper(), .34), (24.5, paper(), .26), (24.45, thud(120), .12)] + [(25.68 + k * .112, tecla(), .11) for k in range(16)] + [(27.45, bell(2350), .09), (28.7, paper(), .16), (28.75, boing(330), .08)]
E += [(30.0, povo(3.35), .10), (30.05, bell(1568), .08), (30.3, bell(1568), .08)] + [(30.05 + k * .47, bumbo(), .20) for k in range(7)] + [(30.05 + k * .1175, tamborim(), .06 if k % 4 else .10) for k in range(28) if k % 8 not in (1, 4)]
E += [(33.35, motor(5.1), .06), (35.0, buzina(), .035)] + [(38.5 + k * .82 + .52, thud(130), .2) for k in range(3)] + [(38.5 + k * .82 + .3, paper(), .16) for k in range(3)]
E += [(41.05 + k * .28, thud(100 + 20 * k), .2) for k in range(3)] + [(41.07 + k * .28, paper(), .14) for k in range(3)] + [(c, paper(), .18) for c in F.CUTS[18:21]] + [(F.CUTS[18 + k], bell(1318 * 1.122 ** (2 * k)), .08) for k in range(3)]
E += [(45.2 + k * .09, paper(), .08) for k in range(14)] + [(46.45, bell(1760), .09), (47.0, boing(220), .07), (F.AVALANCHE + .22, thud(48), .36), (F.AVALANCHE + .05, paper(), .3), (F.AVALANCHE + .25, paper(), .3), (F.AVALANCHE + .3, sting(), .08)]
E += [(F.GOLPE, thud(75), .42), (F.GOLPE + .2, thud(80), .2), (F.SELO, thud(60), .34), (51.34, vento(5.3), .05), (51.4, povo(5.2), .06), (55.2, bell(1760), .08), (57.0, tecla(), .15), (58.0, tecla(), .15), (58.9, tecla(), .12)] + [(61.0 + k * .29, paper(), .05) for k in range(4)] + [(62.36, bell(), .15)]
for t, s, g in E: put(s, t, g)
v, sv = sf.read(F.D + "/audio/narracao.wav"); v = v.mean(1) if v.ndim > 1 else v; assert sv == sr; voz = np.zeros(n); voz[:min(n, len(v))] = v[:n]
# trilha: "terroso" (dedilhado), abaixada quando há fala
tr = music.score(F.DUR + 1, 11, "terroso"); tr = resample_poly(tr, sr, music.SR) if music.SR != sr else tr; tr = tr[:n]
env = np.sqrt(np.maximum(lp(voz ** 2, 8821), 0)); duck = 1 - .55 * np.clip(env / .05, 0, 1)
m = np.stack([voz + x] * 2, 1) + tr * (.19 * duck)[:, None]
sf.write(F.D + "/audio/mix.wav", np.tanh(m), sr)
db = lambda a: 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-9); fala = env > .03
print("voz %.1f dB | efeitos sob a fala %.1f dB | trilha sob a fala %.1f dB" % (db(voz[fala]), db(x[fala]), db((tr[:, 0] * .19 * duck)[fala])))
