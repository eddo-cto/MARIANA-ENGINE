# Campionamento verbalizzato — spiegazioni alternative del pilota 2 (26 dicembre 2026)

Esito da spiegare: con dropout, ottimizzare la metrica "circuito top-k fedele" rende il controllo di localizzazione più cieco su par3 (+0,086) e meno cieco su orand (−0,044). Verifica già fatta: la differenza non condizionata ha lo stesso segno (par3 +0,044, orand −0,057, entrambe p 0,002), quindi la selezione delle reti che passano la metrica non spiega il segno (rilievo G02 del giro v45).

| Ipotesi | prob. stimata | come la tocca il pilota 3 |
|---|---|---|
| 1. Raggiungibilità: Goodhart compare quando un'altra pressione (dropout) impedisce di raggiungere la metrica | 0,25 | previsione P1b (dropout a k fisso) e P2 (orand sempre raggiungibile) |
| 2. Struttura del compito: la parità richiede unità che interagiscono (sinergia), orand è una somma di parti separabili (ridondanza naturale) | 0,25 | non separabile con due compiti; dichiarata come confondimento |
| 3. Margine di k: orand ha k = 5 con minimo necessario 3, par3 ha k = 4 con minimo circa 3 | 0,15 | P1a (k diverso) la confonde con la raggiungibilità; P1b no |
| 4. Instabilità dell'attribuzione sotto dropout (il top-k cambia tra sottoreti) | 0,10 | non testata; da misurare (stabilità del top-k) in un passo successivo |
| 5. Addestramento non arrivato a convergenza con dropout (D par3: 394/400 ad accuratezza 1) | 0,10 | si riportano accuratezza ed esclusioni per condizione |
| 6. Artefatto dell'ablazione con la media | 0,10 | ablazione a zero come controllo (nel pilota 2 stesso segno) |
| 7. Caso | 0,05 | p 0,002 su 500 permutazioni e coerenza tra varianti: poco probabile |
