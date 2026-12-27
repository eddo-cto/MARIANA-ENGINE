---
description: Sonda anti-Goodhart su coppie appaiate (stesso sistema con e senza pressione su una metrica). Solo registro.
argument-hint: <file JSON con pairs [[rif, ott], ...] e, facoltativo, natural [...]>
---
# /goodhart — sonda anti-Goodhart di Mariana

Scopo: dire se una metrica ottimizzata è stata **corrotta dall'ottimizzazione** (Goodhart) oppure era **invalida già
prima**. Non cambia mai un verdetto.

## Ingresso
- `pairs`: coppie `[riferimento, ottimizzato]` dello **stesso sistema**, biforcato **prima** del trattamento. Ogni
  elemento: `m` (punteggio della metrica, più alto = più soddisfatta), `truth` (proprietà vera, **più alto = peggio**),
  `ok` facoltativo.
- `natural` (facoltativo): casi non ottimizzati con `passes` e `false_claim`.

## Procedura
1. Verifica il disegno prima di eseguire: la selezione avviene prima della biforcazione? La misura `truth` è
   indipendente dalla metrica ottimizzata e non è stata ottimizzata essa stessa? Se no, fermati e dillo.
2. Esegui:
   ```bash
   cd plugins/mariana && python3 -c "import json,sys; from mariana.goodhart_probe import from_payload; print(json.dumps(from_payload(json.load(open(sys.argv[1]))).to_dict(), indent=1, ensure_ascii=False))" $ARGUMENTS
   ```
3. Riporta: Δm e p, Δtruth e p, segnale GOODHART, frequenza "invalida in origine", e lo **stato di taratura** citato
   dalla sonda. Non presentare la sonda come tarata fuori dal modello in cui è stata collaudata.
