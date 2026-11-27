#!/bin/bash
# usage: shot.sh URL out.png width height
google-chrome --headless --no-sandbox --disable-gpu --hide-scrollbars --force-device-scale-factor=${DSF:-1} --window-size=$3,$4 --virtual-time-budget=5000 --screenshot=$2 "$1" >/dev/null 2>&1
