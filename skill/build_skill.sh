#!/bin/sh
# Costruisce mariana-engine.skill (pacchetto per claude.ai) dal plugin. Uso: sh skill/build_skill.sh
set -e
R=$(cd "$(dirname "$0")/.." && pwd); T=$(mktemp -d); S=$T/mariana-engine; P=$R/plugins/mariana
mkdir -p $S/reference $S/benchmarks
cp $R/skill/SKILL.md $S/; cp -r $P/mariana $P/scripts $S/; cp -r $P/benchmarks/type1_calibration $S/benchmarks/
cp -r $P/agents $P/commands $S/reference/; cp $P/INVARIANTI_metodo.md $P/API.md $P/GLOSSARY.md $S/reference/ 2>/dev/null || true
find $S -name __pycache__ -prune -exec rm -rf {} +
(cd $T && zip -qr "$R/mariana-engine.skill" mariana-engine); rm -rf $T; echo "$R/mariana-engine.skill"
