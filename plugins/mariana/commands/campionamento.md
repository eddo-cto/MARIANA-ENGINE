---
description: Campionamento verbalizzato su un artefatto o su un disegno sperimentale — ipotesi alternative con probabilità e controllo. Solo registro.
argument-hint: <artefatto, esperimento o conclusione da mettere alla prova>
---
# /campionamento — campionamento verbalizzato di Mariana

Scopo: far emergere ipotesi scartate troppo presto o mai considerate, senza aggiungere rumore.

1. Scrivi fino a 8 ipotesi alternative (errori di disegno, spiegazioni rivali, difetti), ciascuna con: probabilità
   dichiarata PRIMA del controllo (somma ≤ 1), il controllo economico che la deciderebbe.
1b. **Prima di qualsiasi controllo** registra l'impronta: `python3 "$CLAUDE_PLUGIN_ROOT/scripts/run_core.py" --vs-prereg ipotesi.json` e mettila nel payload come `verbalized_sampling_prereg`. Senza impronta la routine segnala PRIORI NON REGISTRATE; se cambi ipotesi o probabilità dopo, segnala IMPRONTA DIVERSA.
2. Esegui i controlli più informativi (meglio 3 controllate che 8 elencate) e annota l'esito.
3. Passa la lista alla routine:
   ```bash
   cd "$CLAUDE_PLUGIN_ROOT" && python3 -c "import json,sys; from mariana.verbalized_sampling import run; print(json.dumps(run(json.load(open(sys.argv[1]))).to_dict(), indent=1, ensure_ascii=False))" ipotesi.json
   ```
4. Riporta i segnali della routine così come escono (BASSA_RESA, rinormalizzazione, troncamento) e i candidati.
   Un candidato non è un rilievo: diventa rilievo solo se regge le regole del core (citazione letterale, difesa,
   attacco) in un `/audit`.
