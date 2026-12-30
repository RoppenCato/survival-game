# films scenes, each in a browser of its own, four at a time (in one browser the card's memory runs out and the picture goes black): sh tools/trailer/all.sh <out dir> <scene ...>
O=$1; shift; printf '%s\n' "$@" | xargs -P ${PAR4:-4} -I{} sh -c 'PAR=1 node tools/trailer/film.js "'"$O"'" {}'
if [ -n "$LOOK" ]; then for k in "$@"; do ffmpeg -v error -y -i "$O/$k.jpg" -vf scale=960:-1 "$O/${k}s.jpg"; done; fi
