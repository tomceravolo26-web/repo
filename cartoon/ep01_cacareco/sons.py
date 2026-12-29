"""Efeitos sintetizados (sem arquivo externo)."""
import numpy as np
from scipy.signal import sosfilt, butter
sr = 44100; r = np.random.default_rng(3); T = lambda d: np.arange(int(d * sr)) / sr
lp = lambda s, k: np.convolve(s, np.ones(k) / k, "same")


def whoosh(): t = T(.34); s = r.normal(0, 1, len(t)); return (lp(s, 14) - lp(s, 90)) * np.exp(-((t - .17) / .06) ** 2) * 3
def thud(f=70): t = T(.4); return np.sin(2 * np.pi * (f * t + 6 * (1 - np.exp(-t * 30)))) * np.exp(-t * 13) + lp(r.normal(0, 1, len(t)), 20) * np.exp(-t * 45) * 1.6
def paper(): t = T(.3); s = r.normal(0, 1, len(t)); return (s - lp(s, 8)) * np.exp(-t * 11) * (.4 + .6 * np.abs(np.sin(t * 90)))
def bell(f=1318): t = T(1.4); return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * d) for m, a, d in [(1, 1, 4), (1.5, .5, 5), (2, .35, 7), (2.67, .15, 9)])
def sting(): t = T(.8); return sum(np.sign(np.sin(2 * np.pi * f * t)) * .3 for f in (233, 277, 330, 392)) * np.exp(-t * 6)
def boing(f=260): t = T(.5); return np.sin(2 * np.pi * (f * t + 9 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 5) / 3)) * np.exp(-t * 7)
def tecla(): t = T(.06); return r.normal(0, 1, len(t)) * np.exp(-t * 90) + np.sin(2 * np.pi * 900 * t) * np.exp(-t * 70)
def buzina(): t = T(.42); return sum(np.sign(np.sin(2 * np.pi * f * t)) for f in (311, 392)) * .3 * np.minimum(1, t * 40) * np.minimum(1, (.42 - t) * 20)
def motor(d): t = T(d); return (np.sign(np.sin(2 * np.pi * 42 * t)) * .3 + lp(r.normal(0, 1, len(t)), 60) * 2) * (.7 + .3 * np.sin(2 * np.pi * 9 * t)) * np.minimum(1, np.minimum(t, d - t) * 4)
def povo(d): t = T(d); s = r.normal(0, 1, len(t)); return sum(sosfilt(butter(2, [f, f * 1.25], "band", fs=sr, output="sos"), s) * (1 + .5 * np.sin(2 * np.pi * q * t + f)) for f, q in ((420, 3.1), (700, 4.3), (1150, 5.2), (1900, 3.7))) * np.minimum(1, np.minimum(t, d - t) * 3)
def bumbo(): return thud(58)
def tamborim(): t = T(.09); return (np.sin(2 * np.pi * 620 * t) + .5 * r.normal(0, 1, len(t))) * np.exp(-t * 60)
def vento(d): t = T(d); return lp(r.normal(0, 1, len(t)), 40) * (1.4 + np.sin(2 * np.pi * .5 * t)) * np.minimum(1, np.minimum(t, d - t) * 2)
