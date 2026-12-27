# Esiti — lotto 2E (27 dicembre 2026). Pre-registrazione: PREREG_lotto2E.md (hash verificato).

## Prova eseguita strutturata — ADOTTATA nella variante 2E-b (scostamento dichiarato)
- Regola pre-registrata (operandi nella citazione, nel testo o costanti): 6/10 prove vere accettate, **2 falsi
  accettati** su 600 alterate (un operando cambiato cadeva per caso su un altro numero del testo). Criterio fallito.
- Variante 2E-b (operandi solo dalla citazione contestata o dalle costanti dichiarate), seme nuovo e 3.000 alterazioni:
  **0 falsi accettati**; 5/10 prove vere accettate. Le 5 respinte usano una costante esterna (aliquota IVA, miglia,
  giorni della settimana, numero di segmenti): restano "da leggere", come prima. Nessun peggioramento possibile: la
  porta può solo togliere retrocessioni, mai aggiungerne.
- Scostamento: la variante è stata scelta dopo aver visto fallire la regola pre-registrata; per compensare è stata
  valutata con seme diverso e 5 volte più alterazioni. Dati in `c2e_esito.json` e `c2e_esito_stretta.json`.

## Segnale DEFENSE LEVER esteso ai ricalcoli
Prima contava solo "senza difesa sarebbe condanna". Una prova eseguita retrocessa a "da leggere" nascondeva la leva
(batteria 2B, A08: premessa di 360 giorni trovata e difesa dall'auditor). Ora conta anche "senza difesa andrebbe letta"
quando la prova è un ricalcolo; non quando è una citazione inventata (lì cade l'accusa, non la difesa). Record-only:
nessun verdetto cambia; il referto deve presentare quei rilievi come aperti.

## Correzione 2E-c dopo l'audit cieco del codice (corsa su dati di natura diversa)
Un auditor cieco ha attaccato `prove.py` eseguendolo e ha trovato **7 modi di far accettare una prova falsa** che il
mio test di falsificazione non vedeva: il test usava alterazioni "naturali" (valore o operando spostati), l'auditor
ingressi costruiti apposta (letture doppie dei numeri: 3,33 letto anche 333; segno perso; letterali `1e3`, `0x10`;
`nan`; ancoraggio fatto di sole costanti; date lette come numeri; espressioni che fanno cadere il parser). È un caso di
Goodhart sul mio stesso controllo: superato il test che avevo scritto, falliva sotto un attacco vero.
Correzioni: una sola lettura per numero (convenzione italiana, date escluse, segno conservato, niente notazione
esponenziale), operandi letti dall'albero sintattico, solo letterali finiti, espressioni ≤ 200 caratteri con soli
caratteri aritmetici, almeno un operando dalla citazione, unicità contata con occorrenze sovrapposte, errori catturati
nel core. Esito: i 9 attacchi riprodotti sono respinti (test `test_prove_attacchi.py`); test di falsificazione con seme
nuovo, 3.000 alterazioni: 0 falsi accettati; prove vere accettate 5/10, come prima.
