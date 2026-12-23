#!/bin/bash
# Rebuilds the toolchain in $WORK (default ./work, git-ignored). Safe to run again.
set -e
R="$(cd "$(dirname "$0")" && pwd)"; W="${WORK:-$R/work}"; mkdir -p "$W/asr" "$W/tts"
[ -d "$W/venv" ] || python3 -m venv "$W/venv"
"$W/venv/bin/pip" install -q numpy soundfile sherpa-onnx==1.13.8 &  # 2.x cannot run this Kokoro voice
(cd "$R/kit/r3" && npm i --silent) &
U=https://github.com/k2-fsa/sherpa-onnx/releases/download
[ -n "$(ls "$W/tts")" ] || curl -sSfL $U/tts-models/kokoro-en-v0_19.tar.bz2 | tar xj -C "$W/tts" &
[ -n "$(ls "$W/asr")" ] || curl -sSfL $U/asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8.tar.bz2 | tar xj -C "$W/asr" &
for j in $(jobs -p); do wait $j; done; echo ready
