Sei un revisore contabile esperto di enti territoriali (d.lgs. 118/2011). Devi controllare un banco di prova: un
collega ha piantato errori numerici nei prospetti di una relazione sul rendiconto. Cartella: DIR. Hai DIR/documento.pdf,
DIR/img/p-NN.png, DIR/consenso.json (valori originali), DIR/voci.md, DIR/pacchetto.json (alterazioni) e la chiave in
CHIAVE (tipo, voci cambiate). Non leggere nient'altro fuori da questi file.
Per OGNI alterazione giudica se la tabella alterata è quella che la contabilità dell'ente imporrebbe:
- per "refuso": è cambiata solo la voce X? (altrimenti discutibile)
- per "propagato": date la voce X e l'origine dichiarata, sono cambiate TUTTE e SOLE le cifre stampate che i prospetti
  dell'ente fanno dipendere da X, con il segno e l'importo giusti? Guarda come sono costruiti i prospetti nel documento.
Esito "valida" se la propagazione è quella imposta; "discutibile" se è sbagliata, se manca o avanza una cifra, o se più
propagazioni sono ugualmente sostenibili. Non correggere nulla.
USCITA: scrivi REVISIONE con una lista di {"id", "esito": "valida"|"discutibile", "motivo"} per tutte le alterazioni.
Rispondi solo "fatto".