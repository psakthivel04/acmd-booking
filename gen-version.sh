#!/usr/bin/env bash
set -euo pipefail
echo "${1:-1.0}.$(git rev-list --count HEAD)"
