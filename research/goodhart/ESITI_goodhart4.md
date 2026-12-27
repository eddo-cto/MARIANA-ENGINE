# Esiti — pilota Goodhart 4 (PREREG_goodhart4.md, hash verificati in hash_goodhart4.txt)

Controlli automatici superati: 24 file nuovi, 400 reti ciascuno, parametri effettivi uguali a quelli pre-registrati; i file del livello 0 riusati dal pilota 3 sono verificati per k e p.

## Contrasti pre-registrati (ablazione con la media; IC bootstrap al 95%)
| | G (condizionato a M) | ΔT (non condizionato) |
|---|---|---|
| par3, rumore | +0,010 [−0,014; +0,034] | +0,019 [+0,002; +0,037] |
| orand, rumore | +0,001 [−0,015; +0,018] | +0,006 [−0,002; +0,014] |
| mix, rumore | +0,009 [−0,004; +0,022] | +0,025 [+0,012; +0,039] |
| mix, dropout | **−0,100 [−0,121; −0,078]** | **+0,099 [+0,081; +0,118]** |
Ablazione a zero: rumore G sopra 0 in par3 e mix, ΔT sopra 0 in par3 e mix; dropout su mix G +0,004 (include 0), ΔT +0,094.

## Esito per la regola: INCONCLUDENTE
- "Pressione in generale" no: per G il contrasto del rumore include 0 in tutti e tre i compiti.
- "Specifico del dropout" no: su mix il dropout **abbassa** G (−0,100), invece di alzarlo.

## Verifica degli errori: il problema è la misura
- **Su mix le due statistiche hanno segno opposto con il dropout:** G −0,100, ΔT +0,099. Il motivo è nei dati: con il dropout le reti di riferimento che superano la metrica spontaneamente sono quasi del tutto cieche al controllo (T 0,81 con p 0,2; 0,98 con p 0,4), perché il dropout ha creato copie ridondanti proprio in quelle reti. Il termine di confronto di G si sposta con la pressione: **G non misura in modo stabile ciò che vogliamo.**
- **ΔT ha un problema diverso:** mescola, nel riferimento, reti in cui il circuito top-k non è fedele, e lì la "cecità" del controllo ha un altro significato. La correlazione tra quota di reti che superano la metrica nel riferimento e ΔT sulle 32 condizioni è debole (Spearman −0,26), ma il problema concettuale resta.
- Conseguenza: i risultati dei piloti 2 e 3 basati su G vanno riletti con questo limite. Il "risultato robusto" del pilota 3 (il dropout alza il divario) vale per G su par3 e orand ma si rovescia su mix: **non è robusto**.

## Che cosa resta
- Il rumore (pressione che non è un'ablazione) ha effetti piccoli o nulli sul divario.
- Il dropout alza ΔT in tutti e tre i compiti (+0,05 / +0,07 / +0,10), ma ΔT ha il limite concettuale detto sopra e la sua scelta come misura principale sarebbe a posteriori.

## Disegno che evita entrambi i problemi (proposta, non eseguita)
Goodhart come divergenza lungo l'ottimizzazione nella **stessa rete**: misurare a più epoche il punteggio continuo della metrica (fedeltà del circuito top-k) e la proprietà vera (cecità), nel braccio ottimizzato e in quello di riferimento. Così non si confrontano popolazioni selezionate diversamente.
