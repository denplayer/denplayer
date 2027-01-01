#!/bin/sh
# Build the Denplayer community site and serve target/dist locally.
# Usage: ./dev.sh [port]   (default 4173)
set -eu
cd "$(dirname "$0")"
PORT="${1:-4173}"
export BLOOD_CALLS=off
mkdir -p target

blood build bl_app.root -o target/page.wasm --emit cdylib --target wasm32-unknown-unknown --opt z
blood build bl_site.main -o target/site-build
cp target/page.wasm target/blood-lang-page.wasm
rm -rf target/dist
./target/site-build target/dist
echo "Denplayer: http://127.0.0.1:$PORT"
exec python3 -m http.server "$PORT" --bind 127.0.0.1 --directory target/dist
