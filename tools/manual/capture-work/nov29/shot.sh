#!/bin/zsh
# usage: shot.sh name  -> 1x-scaled capture of the LSD window
WID=$(swift /tmp/lsdwin.swift | awk '{print $1}' | head -1)
screencapture -x -o -l $WID /tmp/lsd-iph/$1@2x.png
W=$(sips -g pixelWidth /tmp/lsd-iph/$1@2x.png | awk '/pixelWidth/{print $2}')
cp /tmp/lsd-iph/$1@2x.png $1.png
sips --resampleWidth $((W/2)) $1.png >/dev/null
sips -g pixelWidth -g pixelHeight $1.png | tail -2 | tr '\n' ' '; echo
