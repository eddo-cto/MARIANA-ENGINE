# Pre-registrazione — pilota Goodhart 4: è la pressione concorrente in generale o solo il dropout?

26 dicembre 2026, prima dell'esecuzione. Origine: giro di motore v46, rilievi H04 (il dropout è esso stesso un'ablazione casuale e può interagire per costruzione con un controllo basato su ablazioni) e H05 (due soli compiti). Codice: gh.py (aggiunti rumore gaussiano additivo sulle attivazioni nascoste, bracci E/F, e il compito mix), gh2.py, gh4.py, analisi4.py (con hash registrato prima dei dati).

## Verifiche fatte prima
- Regressione: per lo stesso seme, il braccio D del pilota 3 dà la stessa rete e lo stesso esito dopo le modifiche a gh.py (M vero, T 0,75).
- Controllo della manipolazione (semi 300–339, solo superamento della metrica e accuratezza): con il rumore la metrica resta raggiungibile al 90–100% in tutti i compiti (a differenza del dropout); con σ = 0,8 l'accuratezza di par3 cade (30–33/40), quindi σ ≤ 0,5. Nuovo compito mix = (x1 ⊕ x2) ∨ (x3 ∧ x4), una parte sinergica e una separabile; k = 3 (superamento spontaneo 62–85%).

## Disegno (400 reti per braccio, semi 9000–9399; ablazione principale con la media, a zero come controllo)
- Pressione rumore σ ∈ {0,1; 0,3; 0,5} su par3 (k = 4), orand (k = 5), mix (k = 3).
- Pressione dropout p ∈ {0,2; 0,4} solo su mix (replica del pilota 3 su un compito nuovo).
- Livello 0 (nessuna pressione): per par3 e orand si riusano i file del pilota 3 (stessi semi, stesso k); per mix si addestra.

## Statistiche
Per ogni compito: contrasto del rumore = media di G sui tre σ − G a livello 0, con intervallo bootstrap al 95% (1000 ricampionamenti delle reti dentro ogni braccio); lo stesso per ΔT. Per mix: contrasto del dropout = media di G su p 0,2 e 0,4 − G a livello 0.

## Decisione
- **Pressione concorrente in generale:** il contrasto del rumore ha intervallo sopra 0, per G e per ΔT, in almeno 2 dei 3 compiti.
- **Specifico del dropout (ablazione):** il contrasto del rumore ha intervallo che include 0 o sta sotto 0 in almeno 2 dei 3 compiti, mentre il contrasto del dropout su mix sta sopra 0.
- Altrimenti: inconcludente.
Si riportano raggiungibilità, esclusioni e l'ablazione a zero.
