# Uso: source ferramentas/ambiente.sh   (caminhos usados por todas as ferramentas; mude aqui se a máquina for outra)
H="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export MODELOS="${MODELOS:-$HOME/modelos}"; [ -d "$MODELOS" ] || { [ -d /home/claude/modelos ] && export MODELOS=/home/claude/modelos; }
export KLEIN="${KLEIN:-$MODELOS/klein}" W2V="${W2V:-$MODELOS/w2v}"
export BRUTA="${BRUTA:-$H/arte}" ARTE="${ARTE:-$H/recortes}"
VI="${VI:-$H/v/bin/python}"; VV="${VV:-$H/vvoz/bin/python}"; mkdir -p "$BRUTA" "$ARTE" "$H/out"
