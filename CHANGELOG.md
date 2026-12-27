# Changelog — Mariana

## 0.1.0 (27 dicembre 2026)
Prima versione, derivata da Adversarial Audit Engine 1.20.0 (storico in docs/CHANGELOG_AAE_1.x.md).
- Pacchetto rinominato `mariana`, variabili d'ambiente `MARIANA_*`, plugin `mariana-engine`.
- Calibrazioni, lotto 1: calibrazione di tipo I collegata di default; lunghezza minima delle citazioni alzata da 12 a 30
  caratteri (frequenza di corrispondenze casuali); soglia fissa di distorsione da lunghezza dichiarata mal calibrata, con
  test di permutazione come registro; soglie dei valori anomali tarate con limiti. Registro `mariana/soglie.py`.
- Nuovo: sonda anti-Goodhart (`goodhart_probe.py`), campionamento verbalizzato (`verbalized_sampling.py`), reti di
  cogenza (`cogenza.py`). Tutti solo registro.
- Nuovi comandi del plugin: `/goodhart`, `/cogenza`, `/campionamento`, `/calibrazioni`.
- Campionamento verbalizzato collegato al flusso: passo 3b di `/audit`, modello nello `--schema`, test di cablaggio.
- Skill per claude.ai (`skill/`), compagna del plugin; si costruisce con `sh skill/build_skill.sh`.
- Materiale di ricerca in `research/goodhart` e `research/stillicidio`.
