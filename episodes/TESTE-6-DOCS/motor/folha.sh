# folha.sh video saida : 1 quadro a cada 1,0 s
ffmpeg -y -v error -i "$1" -vf "fps=1,scale=200:-1,drawtext=text='%{pts\:hms}':fontsize=18:fontcolor=yellow:x=4:y=4,tile=12x6" -frames:v 1 -q:v 3 "$2"
