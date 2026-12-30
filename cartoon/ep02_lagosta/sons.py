"""Efeitos novos do EP02: mar, apito, avião, bolhas, sirene. O resto vem do EP01."""
import importlib.util, os
_s = importlib.util.spec_from_file_location("sons1", os.path.dirname(os.path.abspath(__file__)) + "/../ep01_cacareco/sons.py"); S1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(S1); globals().update({k: v for k, v in vars(S1).items() if not k.startswith("__")})
env = lambda t, d, a=4: np.minimum(1, np.minimum(t, d - t) * a)
def mar(d): t = T(d); s = r.normal(0, 1, len(t)); return (lp(s, 26) * 2.2 + lp(s, 120) * 3) * (.55 + .45 * np.sin(2 * np.pi * .33 * t + 1)) * env(t, d)
def apito(): t = T(.95); return sum(np.sin(2 * np.pi * f * t + .4 * np.sin(2 * np.pi * 5 * t)) * a for f, a in ((116, .6), (174, .4), (233, .25), (349, .12))) * np.minimum(1, t * 14) * np.minimum(1, (.95 - t) * 5)
def aviao(d): t = T(d); f = 88 - 14 * t / d; ph = 2 * np.pi * np.cumsum(f) / sr; return (np.sign(np.sin(ph)) * .3 + np.sin(ph * 2.01) * .3 + lp(r.normal(0, 1, len(t)), 30) * .8) * np.exp(-((t - d * .5) / (d * .38)) ** 2)
def bolhas(d): 
    z = np.zeros(int(d * sr))
    for _ in range(int(d * 9)): t = T(.09); f = r.uniform(500, 1100); b = np.sin(2 * np.pi * (f * t + 2600 * t * t)) * np.exp(-t * 34); i = int(r.uniform(0, max(1, len(z) - len(b)))); q = z[i:i + len(b)]; q += b[:len(q)] * r.uniform(.4, 1)
    return z
def pulo(): t = T(.4); return np.sin(2 * np.pi * (300 * t + 900 * t * t)) * np.exp(-t * 9)
def nao(): t = T(.5); return np.sign(np.sin(2 * np.pi * 150 * t)) * .3 * np.exp(-t * 5)
def passo(): t = T(.05); return np.sin(2 * np.pi * 1300 * t) * np.exp(-t * 90) + r.normal(0, .3, len(t)) * np.exp(-t * 120)
