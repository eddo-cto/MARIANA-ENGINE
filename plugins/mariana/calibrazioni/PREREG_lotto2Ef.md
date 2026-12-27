# PREREG lotto 2E-f — negativi contabili tra parentesi
Data: 27/12/2026, prima di scrivere il codice.
Difetto osservato (realdoc2): 4 corse su 5 hanno scritto un ricalcolo vero su una riga di tabella con negativi tra
parentesi, "| Net interest income/(expense) | (6,983) | (7,193) | 310 |"; la porta legge 6,983 e 7,193 come positivi e
respinge. Regola 2E-f: SOLO dentro una riga di tabella (riga che comincia con "|"), un numero racchiuso da sole
parentesi tonde in una cella, "| (6,983) |", si legge negativo; la sua precisione non cambia. Fuori dalle tabelle nulla
cambia: "Article 127(6)", "(a)", "(1)" non sono numeri negativi.
Criteri (tutti necessari):
F1 i 4 rilievi respinti di realdoc2 (replay delle risposte raccolte) passano.
F2 la riga coerente originale "| Net interest income/(expense) | (6,983) | (7,193) | 210 |" con lo stesso ricalcolo è respinta.
F3 test 2E-e bis rifatto (tabella interessi BCE): coerenti 0/7, alterate >= 19/21.
F4 golddoc2 (italiano e inglese) 0/150 e 18/18; c2e --stretta 0 falsi; un rinvio "Article 127(6)" in prosa non produce -6;
   suite verde.
Se fallisce un criterio, la regola non si adotta.
