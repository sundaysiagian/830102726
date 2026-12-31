#!/bin/sh
# Kompilasi poc/kendali/kendali.c (tanpa perubahan) ke WebAssembly lalu tanam sebagai base64 di src/kendali.wasm.js.
set -e
cd "$(dirname "$0")"
K=../kendali
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
O="--target=wasm32 -Oz -ffreestanding -fno-builtin -nostdlib -Wall -Iwasm/include -I$K"
clang $O -c "$K/kendali.c" -o "$T/kendali.o"
clang $O -c wasm/penopang.c -o "$T/penopang.o"
wasm-ld --no-entry --strip-all --allow-undefined -z stack-size=16384 "$T/kendali.o" "$T/penopang.o" -o "$T/kendali.wasm"
H=$(sha256sum "$K/kendali.c" | cut -d' ' -f1)
{
  echo "// Dibuat oleh buat_wasm.sh. Jangan disunting."
  echo "export const SHA256_SUMBER = '$H';   // poc/kendali/kendali.c"
  echo "const WASM = '$(base64 -w0 "$T/kendali.wasm")';"
  cat wasm/bungkus.js
} > src/kendali.wasm.js
wc -c "$T/kendali.wasm" src/kendali.wasm.js
