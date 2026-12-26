# a sheet of stills of the filmed scenes: sh trailer/sheet.sh <film dir> <out.jpg> <stills a scene> <scene ...>
D=$1; O=$2; N=$3; shift 3; I=0; A=""; V=""
for s in "$@"; do L=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$D/$s.h264" | tr -d ',\r'); E=$((L / N)); ffmpeg -v error -y -r 60 -i "$D/$s.h264" -vf "select='not(mod(n-$((E / 3))\,$E))',scale=480:-1,tile=${N}x1" -frames:v 1 -fps_mode vfr "$D/$s.jpg"; A="$A -i $D/$s.jpg"; V="$V[$I:v]"; I=$((I + 1)); done
if [ $I = 1 ]; then ffmpeg -v error -y $A "$O"; else ffmpeg -v error -y $A -filter_complex "${V}vstack=inputs=$I" "$O"; fi
