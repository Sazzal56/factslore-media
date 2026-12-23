#!/bin/bash
# Fresh workspace setup: python packages + narrator voice + speech checker (all from PyPI and GitHub releases)
set -e
export MIM_VOICE=${MIM_VOICE:-/home/claude/v/}; mkdir -p "$MIM_VOICE" /home/claude/mim; cd "$MIM_VOICE"
pip install --break-system-packages --root-user-action=ignore -q skia-python opencv-python-headless scipy soundfile kokoro-onnx sherpa-onnx fonttools
G=https://github.com
[ -s kokoro-v1.0.onnx ] || curl -sSfLO $G/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -s voices-v1.0.bin ] || curl -sSfLO $G/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
[ -d asr ] || { mkdir asr; curl -sSfL $G/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | tar xj -C asr; }
echo ready
