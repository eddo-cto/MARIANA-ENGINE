# Esiti — lotto 2B
27 dicembre 2026. Pre-registrazione: PREREG_lotto2B.md, ADDENDUM_lotto2B.md, ADDENDUM2_lotto2B.md, VS_lotto2B.md
(hash in hash_lotto2B.txt, verificati prima di scrivere qui).

## Parte D — analisi deterministiche (eseguite: `c2b_deterministico.py`, esito in `c2b_deterministico_esito.json`)

### D1. `_MIN_CONTEXT_CHARS` (12) — INERTE
Il core arriva a `negation_context_risk` solo da `classify`, cioè dopo `is_grounded` (citazione normalizzata ≥ 30) o
dal ramo a frammenti (ogni frammento ≥ 30 dopo una normalizzazione che può solo accorciare). Prova empirica: 9.019
chiamate su 20.000 citazioni casuali, lunghezza minima 30. La soglia di 12 non può scattare finché vale 12 ≤ 30; un test
lo sorveglia. Nessuna taratura possibile né necessaria. **Ipotesi confermata.**

### D2. `coerenza_apparente` (0,6) — regola esplicita
- (a) A livello di indipendenza 1 la soglia non è mai decisiva: il governatore dà già NOT_INTERNALLY_VERIFIABLE.
- (b) A livello ≥ 2, "punteggio ≥ 0,6" equivale esattamente a: *tutti i rilievi reggono* E *nessuno va all'esperto* E
  *nessun limite interno dichiarato* E *copertura incompleta* (unica combinazione su 16, per ciascun livello).
- (c) Nelle 47 corse reali conservate nessuna ha zero limiti dichiarati (anche perché alcune porte aggiungono limiti
  da sole): la combinazione non si è mai presentata.
Conclusione: non è una soglia da tarare ma una regola logica scritta come numero. Registrata come `REGOLA_ESPLICITA`.
Non si cambia il codice in questo lotto. Nota: di fatto il segnale è quasi irraggiungibile; se lo si vuole utile a
livello ≥ 2 va riprogettato (non tarato).

## Parte B — batteria pilota
Generata (12 artefatti, cieca, chiave fuori dal repository). Da eseguire nella corsa di verifica reale.
