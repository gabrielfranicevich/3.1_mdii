#!/usr/bin/env bash
set -euo pipefail

rtk python3 final/scripts/separar_teorico.py
rtk python3 final/scripts/compilar_teorico.py
