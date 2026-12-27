# Pre-registrazione — lotto 2B (soglie nel percorso dei verdetti)
27 dicembre 2026, prima di eseguire le analisi e prima di generare la batteria.

Soglie non tarate nel percorso (registro, segnale del core): `_MIN_CONTEXT_CHARS` 12, `coerenza_apparente` 0,6,
`DEEP_CAUSAL_MIN_FINDINGS` 5, `_ALL_HELD_MIN` 5.

## Parte D — analisi deterministiche (eseguibili subito)
D1. `_MIN_CONTEXT_CHARS`. Ipotesi: è dominata da `_MIN_QUOTE_CHARS` (30): ogni citazione che raggiunge
`negation_context_risk` dal core ha già lunghezza normalizzata ≥ 30. Verifica: lettura dei chiamanti + prova su tutti i
percorsi (`classify` esatto e a frammenti). Esito atteso → stato `INERTE` (nessuna taratura possibile né necessaria
finché vale la dominanza; un test lo sorveglia). Se l'ipotesi cade → resta NON_TARATA.
D2. `coerenza_apparente`. Il punteggio è una somma di 5 segnali discreti divisa per 5. Verifica: enumerazione completa
delle combinazioni per i livelli di indipendenza 1–4. Domande: (a) a livello 1 la soglia cambia il verdetto del
governatore? (b) a livello ≥ 2 a quale regola logica equivale "≥ 0,6"? (c) quanto spesso le combinazioni che la fanno
scattare compaiono nelle corse reali conservate? Esito: la soglia viene riscritta nel registro come la regola logica
equivalente, con stato `REGOLA_ESPLICITA`; nessun cambiamento al codice in questo lotto.

## Parte B — batteria pilota (da eseguire nella corsa di verifica reale)
Scopo: misurare, non ancora fissare, `_ALL_HELD_MIN` e `DEEP_CAUSAL_MIN_FINDINGS`.
- 12 artefatti brevi (400–700 parole), generati con difetti piantati e chiave privata fuori dalla cartella dell'auditor:
  V = 4 validi "quasi sbagliati" (nessun difetto); D = 4 con 3 difetti indipendenti in celle diverse;
  R = 4 con una premessa sbagliata che si propaga in 3 errori a valle (radice comune) + 1 difetto indipendente.
- Ogni artefatto è controllato da un sotto-agente nuovo e cieco (nessun accesso alla chiave), con il flusso Mariana
  completo fino al core; deep-causal eseguito sempre (per poter valutare la regola a posteriori), giudice cieco separato.
- Misure: per artefatto, rilievi vivi n, "tutti reggono" sì/no, difetti piantati ritrovati, radici dichiarate e
  etichetta del giudice, radice piantata ritrovata sì/no.
- Regole di lettura (fissate ora):
  - `_ALL_HELD_MIN`: per ogni n in 3..8, costo = quota di artefatti V bloccati; beneficio = quota di artefatti D/R con
    difetti non trovati che vengono bloccati. Si riporta la tabella; la soglia NON viene cambiata con 12 artefatti.
  - `DEEP_CAUSAL_MIN_FINDINGS`: per ogni soglia 2..8, quota di artefatti R in cui il trigger scatta e la radice piantata
    è ritrovata e sostenuta, contro quota di artefatti V/D in cui scatta e produce una radice sostenuta spuria. Si
    riporta la tabella; la soglia NON viene cambiata con 12 artefatti.
- Indipendenza: livello 1 (stesso modello per generare, auditare e giudicare): dichiarato come limite principale.
- Contaminazione: chi genera conosce i difetti; gli auditor ricevono solo il testo, con nomi neutri.

## Criterio di onestà
Con 12 artefatti nessuna soglia viene dichiarata tarata: l'esito massimo è "misurata su pilota" (TARATA_CON_LIMITI solo
se i due errori sono entrambi nulli e l'intervallo lo consente; altrimenti NON_TARATA con la tabella).

## Scostamenti
Ogni scostamento va dichiarato in ESITI_lotto2B.md.
