#!/bin/zsh
cd "${0:A:h}"
export PORT="${PORT:-4190}"
(sleep 1; open "http://127.0.0.1:${PORT}/") &
python3 server.py
