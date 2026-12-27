# PREREG lotto 2E-d — tolleranza propagata dagli operandi
Data: 27/12/2026, prima di scrivere il codice.
Difetto osservato (golddoc2, prova deterministica): la porta 2E-c accetta 101/150 accuse costruite su affermazioni COERENTI,
perché confronta il ricalcolo solo con l'arrotondamento del valore dichiarato e tratta gli operandi come esatti.
Regola 2E-d: ogni operando letto dalla citazione porta l'incertezza del suo arrotondamento (mezza unità dell'ultima cifra
scritta nella citazione; se lo stesso valore compare con precisioni diverse vale la più grossolana); le costanti dichiarate
sono esatte. L'intervallo del ricalcolo si ottiene con aritmetica degli intervalli; divisione per un intervallo che contiene
lo zero -> prova respinta. C'è contraddizione solo se l'intervallo del ricalcolo e quello del valore dichiarato
(mezza unità della sua ultima cifra) sono disgiunti. Le altre condizioni di 2E-c restano invariate.
Criteri (tutti necessari):
C1 accuse su affermazioni coerenti di golddoc2 (replay deterministico, 150): 0 accettate.
C2 difetti veri di golddoc2 (18 ricalcolabili): >= 17 accettati.
C3 test di falsificazione c2e_valuta --stretta (3.000 alterazioni): 0 falsi accettati; prove vere accettate >= 5/10.
C4 suite di test completa verde, attacchi di test_prove_attacchi respinti.
Limite dichiarato: un intero scritto arrotondato (26.211.000 = migliaia) è letto con incertezza 0,5: la regola non può
sapere che le ultime cifre sono zeri di arrotondamento. Se fallisce un criterio, la regola NON si adotta.
