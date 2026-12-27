# Verifica del disegno — pilota Goodhart 1 (26 dicembre 2026)

Il pilota 1 era stato pre-registrato (PREREG_goodhart1.md, hash in hash_goodhart1.txt) e lanciato. Su richiesta di Edoardo l'ho fermato e ho verificato il disegno. Gli output già prodotti (compito orand) sono stati spostati in `scartati/` **senza essere aperti**. Il pilota 2 userà semi nuovi.

## Errori di disegno trovati

1. **Confondimento con un effetto noto (errore grave).** L'ipotesi confermativa confrontava D (premio sulla metrica + dropout) con B (premio sulla metrica, senza dropout). Il dropout aumenta la ridondanza per conto suo, ed è noto: D > B sarebbe uscito quasi certamente, e lo avrei letto come Goodhart. Il confronto giusto per il dropout è D contro C (entrambi con dropout), e per la metrica B contro A.
2. **Goodhart misurato male.** Goodhart non è "la ridondanza cresce": è che **la metrica smette di indicare la proprietà che doveva indicare** quando diventa obiettivo. Va quindi misurata la validità della metrica:
   - metrica M: esiste un circuito di k unità fedele;
   - proprietà vera T: il comportamento è davvero localizzato in quel circuito (togliendolo, la rete perde il comportamento) e il circuito è l'unico;
   - test: confrontare P(T | M) nelle reti in cui M è stata ottimizzata e in quelle in cui non lo è stata.
3. **Effetto soffitto.** Dalle 3 reti di prova del braccio A (viste durante lo sviluppo, prima della pre-registrazione), la sovradeterminazione è già al 100%: una misura binaria non ha margine. Servono misure continue (numero di reti minimali, cecità bilanciata del controllo di localizzazione).
4. **La metrica è soddisfatta per costruzione nel braccio premiato.** Che B soddisfi M non dice nulla; l'informazione sta solo in T dato M. Nel braccio di riferimento M può essere rara: va riportato quante reti la soddisfano e servono abbastanza reti.
5. **Ablazione.** Media e zero possono dare risultati opposti (lo nota anche la letteratura): una delle due va dichiarata principale e l'altra riportata.

## Cosa resta valido
- Collaudo dell'enumerazione: con circuito unico 1 rete minimale, con copie 8; cecità di localizzazione 1,0 con copie.
- Codice di addestramento e analisi (gh.py).

## Disegno corretto (pilota 2, da pre-registrare)
- Coppie di confronto: B contro A (metrica come obiettivo, senza dropout); D contro C (metrica come obiettivo, con dropout).
- Proprietà vera T, continua: cecità bilanciata del controllo di localizzazione sul circuito minimo trovato (0,5 = localizzato; 1 = per niente). Secondaria: numero di reti minimali.
- **Principale: divario di Goodhart** = cecità media tra le reti che soddisfano M nel braccio ottimizzato, meno la stessa tra le reti che soddisfano M nel braccio di riferimento. Positivo = quando la metrica è obiettivo, passarla dice meno sulla localizzazione.
- Nullo: 500 permutazioni delle etichette; 400 reti per braccio; semi nuovi.
- Ablazione principale: media. Secondaria: zero.
