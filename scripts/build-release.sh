#!/usr/bin/env bash
# Build dist/voice-builder.zip for uploading to claude.ai (the zip holds the skill folder).
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
rm -f dist/voice-builder.zip
(cd skills && zip -qr ../dist/voice-builder.zip voice-builder -x '*/__pycache__/*' '*.DS_Store')
echo "Built dist/voice-builder.zip"
