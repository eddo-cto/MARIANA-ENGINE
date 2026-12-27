# Pre-registrazione — lotto 2E (27 dicembre 2026): prova eseguita strutturata

Campo nuovo, facoltativo, del rilievo: `accusation.execution = {"expression": "1200*8.5", "result": 10200,
"contested_quote": "<passo letterale del testo che contiene il valore contestato>", "stated_value": 12000}`.
Regola: il core accetta la prova come aderente solo se (1) l'espressione è aritmetica pura e si ricalcola uguale a
`result` entro l'arrotondamento; (2) `contested_quote` supera il controllo di aderenza normale; (3) `stated_value`
compare nella citazione; (4) ogni operando compare nella citazione, nel testo o tra le costanti dichiarate;
(5) `stated_value` ≠ `result` oltre l'arrotondamento. Altrimenti resta "da leggere".
Valutazione: falsi accettati su prove alterate (valore, operando, citazione, valore dichiarato) = 0, misurato in modo
deterministico prima dell'adozione; quota di difetti numerici veri accettati misurata nella corsa di verifica reale.
