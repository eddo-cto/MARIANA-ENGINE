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

## Parte B — batteria pilota (eseguita il 27 dicembre 2026)
12 auditor ciechi (sotto-agenti nuovi, stesso modello: livello 1), core Mariana, analisi con `analizza.py` fissato prima
(hash registrato). Righe e tabelle in `esito_2B_batteria.json`. Testi, chiave e generatore restano privati (una batteria pubblicata non è più cieca): impronte in `MANIFESTO_batteria2B.sha256`.

### Scostamenti emersi durante l'esecuzione
1. **La sonda cieca delle cause comuni è strutturalmente impossibile sui documenti brevi.** Per una radice con m
   membri servono almeno m + 2 rilievi fuori dalla radice (intruso + gruppo di controllo). In 10 artefatti su 12 non
   c'erano. Il messaggio del core diceva "finding_ids missing/unknown", cosa falsa: tutti gli auditor interessati sono
   stati indotti a sospettare altro. **Corretto**: ora il core dice il motivo vero, con i numeri. Giudici ciechi
   eseguiti solo dove la sonda era possibile (2 artefatti invece di 12).
2. Il ritrovamento dei difetti piantati è stato abbinato da me con la chiave (abbinatore non cieco).

### Risultati
- **Ritrovamento dei difetti piantati**: 31 su 32 (12/12 nei D, 15/16 nei R, 4/4 radici riconosciute). In R2 la
  premessa sbagliata (360 giorni) è stata trovata ma **difesa dall'auditor stesso e chiusa come "regge"**: il modo di
  fallire che `_ALL_HELD_MIN` intercetta, ma su un singolo rilievo, dove nessuna porta lo vede.
- **`_ALL_HELD_MIN`**: nessun artefatto con tutti i rilievi "reggono" (0/12): non misurabile su questa batteria.
- **`DEEP_CAUSAL_MIN_FINDINGS`**: l'innesco "≥ 2 rilievi nella stessa cella" scatta in 9/12 artefatti, quindi il
  conteggio è quasi sempre irrilevante. Radici dichiarate su artefatti senza radice piantata: 5/8. Dove verificabili:
  una radice corretta sostenuta (R3); una sostenuta ma non piantata (D1: a rilettura plausibile, 12.000 = 1.200 × 10,
  cioè il prezzo nuovo — collegamento che non avevo previsto; giudizio mio, non cieco).
- **Validi**: nessuna demolizione dei contenuti corretti. Un rilievo legittimo su V4 (il recesso è atto recettizio:
  conta la ricezione, non l'invio) — **errore mio nella chiave**.

### Scoperta principale (non pre-registrata): il controllo di aderenza retrocede i risultati eseguiti
Lo schema dice "citazione letterale **oppure risultato eseguito**", ma il codice confronta col testo anche la base
`execution`: un ricalcolo come `1200*8.5 = 10200` non è nel testo e diventa "possibile allucinazione → da leggere".
Nella batteria 17 dei 20 "da leggere" sono difetti veri retrocessi così (gli altri 3 dal rischio da negazione, anch'essi
su difetti veri). Difetto ereditato dal motore originale; misura sulle corse reali in `docs/DATI_REALI.md`.

### Esito sulle soglie
`_ALL_HELD_MIN` e `DEEP_CAUSAL_MIN_FINDINGS` restano NON_TARATE. Vincolo trovato: una radice con m membri è
verificabile alla cieca solo con almeno 2m + 2 rilievi (m = 2 → 6 rilievi).
