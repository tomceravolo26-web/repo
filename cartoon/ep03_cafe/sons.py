"""Efeitos novos do EP03: fogo, fósforo, vapor, trem, grãos, moeda. O resto vem do EP02 e do EP01."""
import importlib.util, os
_s = importlib.util.spec_from_file_location("sons2", os.path.dirname(os.path.abspath(__file__)) + "/../ep02_lagosta/sons.py"); S2 = importlib.util.module_from_spec(_s); _s.loader.exec_module(S2); globals().update({k: v for k, v in vars(S2).items() if not k.startswith("__")})
def fogo_(d):
    t = T(d); s = r.normal(0, 1, len(t)); z = (lp(s, 60) * 2.6 + lp(s, 14) * .5) * env(t, d, 6)
    for _ in range(int(d * 16)): i = int(r.uniform(0, max(1, len(z) - 900))); q = z[i:i + 800]; q += r.normal(0, r.uniform(.3, 1.3), len(q)) * np.exp(-np.arange(len(q)) / r.uniform(40, 160))
    return z
def risco(): t = T(.5); s = r.normal(0, 1, len(t)); return (s - lp(s, 6)) * np.minimum(1, t * 30) * np.exp(-t * 7) * .8
def vapor_(d): t = T(d); s = r.normal(0, 1, len(t)); return (s - lp(s, 5)) * .5 * env(t, d, 3)
def tchu(d): t = T(d); s = r.normal(0, 1, len(t)); return (lp(s, 9) * 1.5 + lp(s, 40) * 1.6) * np.exp(-((t * 5.2) % 1) * 4.5) * env(t, d, 8)
def graos_():
    z = np.zeros(int(.6 * sr))
    for _ in range(46): i = int(abs(r.normal(.18, .13)) * sr); q = z[i:i + 500]; q += r.normal(0, .5, len(q)) * np.exp(-np.arange(len(q)) / 60) if len(q) else 0
    return z
def moeda_(): t = T(.5); return (np.sin(2 * np.pi * 2637 * t) + .6 * np.sin(2 * np.pi * 3951 * t) + .3 * np.sin(2 * np.pi * 5274 * t)) * np.exp(-t * 11)
