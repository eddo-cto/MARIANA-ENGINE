# ESITI rankI2 — conferma della porta senza la goccia sui valori (gold nuovo: 12 insiemi, 94 brani, 330 coppie, 87 vere)
P (propagatore, 8 corse): precisione 0,996, richiamo 0,855, F1 0,918, kappa 0,91.
P+S' (copia verificata, regola congelata): precisione 1,00, richiamo 0,425, kappa 0,99.  S' da sola: 1,00 / 0,31.
S (porta completa TAU 3): precisione 1,00, richiamo 0,37; nessun falso "stessa origine" (0 dovuti a g1, contro 55 in rankI).
H5 (precisione P+S' >= 0,75, IC inferiore >= 0,60): 1,00, IC 1,00-1,00. RAGGIUNTA.
H6 (P+S' − P >= 0,15): +0,004. NON raggiunta: qui il propagatore era già quasi perfetto in precisione.
Lettura: la regola "copia verificata" ha precisione alta in entrambi i gold (0,82 in rankI, esplorativo; 1,00 qui,
confermativo), quindi regge come ETICHETTA di alta fiducia; non serve come FILTRO quando il propagatore è già preciso, e
costa sempre richiamo (circa 0,42). Uso raccomandato: due livelli (copia verificata / origine comune ipotizzata), non filtro.
Avvertenza forte: il gold rankI2 è risultato molto più facile di rankI per il propagatore (F1 0,92 contro 0,60). Il controllore
ha segnalato indizi di genere (chiuse promozionali negli aggregatori) e i brani indipendenti dichiarano spesso il proprio
metodo. La difficoltà del gold è una variabile non controllata: le prestazioni assolute del propagatore NON sono stimate in
modo robusto (tra 0,60 e 0,92 a seconda del gold). Serve un gold reale, non generato.
