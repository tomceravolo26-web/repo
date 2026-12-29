"""Narração do canal: usa scripts/tts.py com pausas mais curtas (0,12 / 0,22 / 0,28 s).
Uso: python3 voz.py roteiro.txt pasta_saida [velocidade=1.05]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import tts
tts.PAUSE_SENT, tts.PAUSE_PARA, tts.PAUSE_ELLIPSIS = .12, .22, .28
if __name__ == "__main__": tts.main(sys.argv[1], sys.argv[2], "pf_dora", float(sys.argv[3]) if len(sys.argv) > 3 else 1.05)
