#!/usr/bin/env bash
set -euo pipefail
umask 077
melisa_node_version=26.15.1
runtime_dir=/workspace/development/runtime
archive_name="node-v${melisa_node_version}-linux-x64.tar.xz"
node_dir="$runtime_dir/node-v${melisa_node_version}-linux-x64"
if [ ! -x "$node_dir/bin/node" ]; then
  mkdir -p "$runtime_dir/downloads"
  cd "$runtime_dir/downloads"
  curl -fL --retry 3 --connect-timeout 30 --output "$archive_name" "https://nodejs.org/dist/v${melisa_node_version}/${archive_name}"
  curl -fsSL --retry 3 --output "SHASUMS256-v${melisa_node_version}.txt" "https://nodejs.org/dist/v${melisa_node_version}/SHASUMS256.txt"
  grep "  ${archive_name}$" "SHASUMS256-v${melisa_node_version}.txt" | sha256sum --check -
  tar -xJf "$archive_name" -C "$runtime_dir"
  rm -f "$archive_name"
fi
if [ ! -x "$node_dir/bin/node-real" ]; then
  mv "$node_dir/bin/node" "$node_dir/bin/node-real"
fi
cp /opt/melisa/node-sequential.sh "$node_dir/bin/node"
chmod 755 "$node_dir/bin/node"
"$node_dir/bin/node" --version
