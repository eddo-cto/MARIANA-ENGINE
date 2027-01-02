Sei un trascrittore contabile. Documento: una relazione dell'organo di revisione sul rendiconto di un ente locale.
Cartella di lavoro: DIR. Hai: DIR/documento.pdf, DIR/testo.txt (testo estratto, può mancare delle tabelle-immagine),
DIR/img/p-NN.png (una immagine per pagina). Le tabelle importanti spesso sono immagini: guardale con Read sulle png.

COMPITO: per ciascuna voce dell'elenco, trova nel documento il valore STAMPATO riferito all'esercizio del rendiconto
(non agli anni precedenti) e copialo esattamente, con la pagina (numero del file p-NN) e l'etichetta come stampata.
Elenco delle voci (codice: significato):
- cassa_1_1: fondo cassa al 1° gennaio
- risc_res: riscossioni in conto residui
- risc_comp: riscossioni in conto competenza
- risc_tot: riscossioni totali
- pag_res: pagamenti in conto residui
- pag_comp: pagamenti in conto competenza
- pag_tot: pagamenti totali
- pag_az_esec: pagamenti per azioni esecutive non regolarizzate
- cassa_31: fondo di cassa al 31 dicembre
- ra_res: residui attivi da residui
- ra_comp: residui attivi da competenza
- ra_tot: residui attivi totali
- rp_res: residui passivi da residui
- rp_comp: residui passivi da competenza
- rp_tot: residui passivi totali
- fpv_c: FPV per spese correnti
- fpv_k: FPV per spese in conto capitale
- A: risultato di amministrazione (A)
- B: parte accantonata (B)
- C: parte vincolata (C)
- D: parte destinata agli investimenti (D)
- E: parte disponibile (E)
- O1: O1 risultato di competenza di parte corrente
- acc_c: risorse accantonate di parte corrente
- vinc_c: risorse vincolate di parte corrente
- O2: O2 equilibrio di bilancio di parte corrente
- var_acc_c: variazione accantonamenti di parte corrente
- O3: O3 equilibrio complessivo di parte corrente
- Z1: Z1 risultato di competenza in c/capitale
- acc_k: risorse accantonate in c/capitale
- vinc_k: risorse vincolate in c/capitale
- Z2: Z2 equilibrio di bilancio in c/capitale
- var_acc_k: variazione accantonamenti in c/capitale
- Z3: Z3 equilibrio complessivo in c/capitale
- saldo_pf: saldo partite finanziarie
- W1: W1 risultato di competenza
- acc_tot: risorse accantonate (totale)
- vinc_tot: risorse vincolate (totale)
- W2: W2 equilibrio di bilancio
- var_acc: variazione accantonamenti (totale)
- W3: W3 equilibrio complessivo
- saldo_comp: saldo gestione competenza
- saldo_fpv: saldo FPV
- saldo_res: saldo gestione residui
- av_appl: avanzo esercizi precedenti applicato
- av_non_appl: avanzo esercizi precedenti non applicato
- fpv_af: fondo pluriennale vincolato per incremento di attività finanziarie (di spesa), nel prospetto del risultato
  di amministrazione o negli equilibri (riga C/1)
- dis_preg: disavanzo pregresso nel riepilogo/conciliazione del risultato (es. "Disavanzo pregresso Danc"), con segno
  negativo

REGOLE
- Copia, non calcolare: mai un valore ottenuto per differenza o somma. Se la voce non è stampata, scrivi null.
- Segno: negativo se stampato con '-', '(-)' riferito al valore, o tra parentesi tonde come importo. Le colonne '(+)/(-)'
  che indicano solo l'operazione NON rendono negativo il valore.
- Se la stessa voce compare più volte con lo stesso valore, indica la prima pagina; se compare con valori diversi,
  scrivi il valore del prospetto principale e annota l'altro in "nota".
- Usa la notazione con punto decimale senza separatori delle migliaia: 1.234.567,89 -> "1234567.89".
- "pag_az_esec", "saldo_pf", "fpv_af", "dis_preg", "av_non_appl": scrivi "0.00" solo se stampati come zero o
  trattino nella riga; se la riga manca, null.
- E (parte disponibile): se la riga "E) parte disponibile" è stampata a zero e il disavanzo è su una riga separata
  (es. "disavanzo da ripianare", "disavanzo complessivo"), scrivi il disavanzo con segno negativo e annota in "nota".
- Non cercare il documento su internet; usa solo i file della cartella.

USCITA: scrivi il file DIR/out/TRASCRITTORE.json con un oggetto {"codice": {"valore": "...", "pagina": N,
"etichetta": "...", "nota": "..."} oppure null, ...} per TUTTI i codici dell'elenco. Poi rispondi solo "fatto".
