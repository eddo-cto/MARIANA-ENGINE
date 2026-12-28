# ESITI rankI — propagatore come analista delle perifrasi; stillicidio come porta a soglia
Gold: 12 insiemi, 90 brani, 298 coppie di cui 97 "stessa origine" (generatore Sonnet; controllore: 76 ok, 9 dubbi, 5 incoerenti).
B (regola attuale: testo identico): precisione 1, richiamo 0 (nessuna copia letterale esatta nel gold), F1 0.
P (propagatore, Haiku, 8 corse): precisione 0,54, richiamo 0,70, F1 0,60 (per corsa 0,51-0,73).
S (porta a soglia, TAU 3): precisione 0,44, richiamo 0,61, F1 0,51. Falsi "stessa origine": 75, di cui 55 dovuti alla goccia g1
(valori condivisi): il rischio dichiarato prima dei dati si è verificato.
P+S (verifica >= 2): precisione 0,587, richiamo 0,591, F1 0,586.
H1 (F1 P − B >= 0,15): +0,60, IC 0,54-0,69. Raggiunta, ma contro un confronto debole (B non trova nulla senza copie esatte).
H2 (precisione +0,05 e richiamo −0,10 al più): +0,047 (IC 0,001-0,09) e −0,106 (IC 0,04-0,20). NON raggiunta, di poco su
entrambi i criteri.
H3 (stabilità): kappa di Fleiss P 0,57, P+S 0,70. La porta rende le corse più concordi.
H4: S da sola peggio di P.
Sensibilità senza brani incoerenti: stessa direzione (S F1 0,47; P 0,51-0,73 per corsa).
Qualitativo: il propagatore tende a fondere origini indipendenti che riportano lo stesso atto o dato (diverse corse lo
dichiarano); è il suo errore principale (precisione 0,54).
ESPLORATIVO, NON pre-registrato (regola vista dopo i dati): togliendo g1, la porta diventa un rivelatore di copie ad alta
precisione: P+S' (somma senza g1 >= 1) precisione 0,82, richiamo 0,42; S' da sola (TAU 2) precisione 0,88, richiamo 0,31.
Suggerisce un uso a due livelli: "copia verificata" quando la porta senza g1 scatta, "origine comune ipotizzata" altrimenti.
Va confermato su un gold nuovo prima di qualsiasi uso.
Limiti: gold sintetico; generatore e propagatore dello stesso fornitore; un solo giro.
