#!/bin/sh
# Renderiza todo en calidad final y empaqueta. Tarda bastante (solo CPU).
set -e
cd "$(dirname "$0")"
for s in casa plaza hogar super ambu obra cola objetos cenital portada; do python3 $s.py f; done
python3 sprites.py
python3 empaqueta.py
