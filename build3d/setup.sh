#!/bin/bash
# prepara a maquina: bash setup.sh
cd "$(dirname "$0")"; set -e
pip install --break-system-packages -q numpy scipy soundfile kokoro-onnx onnx playwright
[ -d node_modules/three ] || npm i --no-save three@0.170 >/dev/null
python3 -c "from playwright.sync_api import sync_playwright as s
with s() as p: p.chromium.launch().close()" || python3 -m playwright install --with-deps chromium
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -e $f ] || curl -sSLf -o $f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
[ -f kt.onnx ] || python3 patch_voice.py
echo pronto
