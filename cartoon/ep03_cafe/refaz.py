"""Mostra os blocos onde aparecem os planos pedidos. Uso: python3 refaz.py ID cena[:arg] ..."""
import sys; alvo = sys.argv[2:]; sys.argv = sys.argv[:2]; import serie as s
K = [k for k, q in enumerate(s.SH) if any(a.split(":")[0] == q[3][0] and (":" not in a or a.split(":")[1] in map(str, q[3][1:])) for a in alvo)]
print(*sorted({b for k in K for b in range(s.NB) if s.BL[b] < (s.fim(k) + .1) * 30 and s.BL[b + 1] > (s.TS[k] - .1) * 30}))
