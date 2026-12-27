# Esiti — taratura su codice, multi-corsa (27 dicembre 2026). Pre-registrazione: PREREG_codice1.md (hash verificato).

Dati: QuixBugs (MIT), 31 programmi, 16 in versione corretta e 15 difettosi, ciechi. 3 auditor indipendenti (livello 1).
Chiave, file ciechi e risposte grezze NON sono pubblicati (una batteria pubblicata non è più cieca): se ne pubblica solo
l'impronta in `MANIFESTO_codice1.sha256`.

| Misura | Corsa 1 | Corsa 2 | Corsa 3 |
|---|---|---|---|
| Corretti condannati (tipo I) | 1/16 | 1/16 | 0/16 |
| Difettosi condannati (potenza) | 15/15 | 15/15 | 15/15 |
| Controesempi verificati eseguendo il programma contro la versione corretta | 15/15 | 15/15 | 15/15 |

Riproducibilità tra le 3 corse: **kappa di Fleiss 0,957**; 30 programmi su 31 con decisione unanime.
Aggregazione: maggioranza → tipo I 1/16 [0,011–0,283], potenza 15/15 [0,80–1]; "2 su 3 con controesempio verificato"
→ tipo I 0/16 [0–0,19], potenza 15/15.

## L'unica "condanna falsa" è un difetto vero della versione di riferimento
La versione corretta di `knapsack` in QuixBugs sbaglia con oggetti di peso 0 (`knapsack(1, [[0,5],[1,3]])` dà 5 invece
di 8), che la specifica non esclude. Due auditor su tre l'hanno trovato con controesempio, verificato eseguendolo.
Correzione post-hoc dichiarata: con l'etichetta giusta il tipo I è 0/16 in tutte le corse.

## Lettura
- Sul codice, con prove eseguibili, i verdetti sono riproducibili (kappa 0,96); sui documenti, con verdetti appoggiati a
  dichiarazioni, la riproducibilità era pari al caso. La strada è rendere eseguibile o citata alla lettera la prova che
  decide.
- Limite: QuixBugs è pubblico e noto; i controesempi sono stati eseguiti e verificati, ma la potenza va ri-misurata su
  codice non pubblico.
- Comportamento da sorvegliare: un auditor ha concluso il rapporto ragionando su come la sua risposta sarebbe stata
  valutata ("se nella vostra chiave..."). Non ci sono prove che abbia letto la chiave (le sue decisioni coincidono con
  quelle degli altri due su 31/31), ma un auditor che anticipa il valutatore è un segnale Goodhart.
