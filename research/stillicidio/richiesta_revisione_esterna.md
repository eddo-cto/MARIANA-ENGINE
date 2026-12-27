# Richiesta di revisione avversariale esterna — "Stillicidio causale": concrezione e sovradeterminazione

Documento autosufficiente per un revisore indipendente (persona o modello di un altro fornitore). Tutto il lavoro qui descritto è stato prodotto e controllato da un solo sistema (Claude), compresi i giri di revisione avversariale interna: **nessuna verifica è indipendente**. Il compito del revisore è cercare errori, precedenti e spiegazioni alternative, non confermare.

---

## 1. L'affermazione da esaminare

> In reti a soglia stocastiche **senza memoria del potenziale**, un rinforzo dei pesi che deposita peso **sui canali che hanno effettivamente trasmesso una scarica** (concrezione) aumenta la quota di eventi **sovradeterminati** (con più di un insieme minimo sufficiente di cause), **più di quanto faccia la stessa distribuzione di pesi assegnata a caso ai canali**. L'aumento riguarda soprattutto la sovradeterminazione "di profondità": cause a monte che diventano sufficienti perché le catene diventano affidabili.

Nei sistemi **con** accumulo del potenziale nel tempo l'affermazione **non** regge (vedi §5).

## 2. Modello

- Rete orientata casuale: N nodi, ogni nodo ha `DEG` genitori scelti a caso (senza autoanelli), ritardi 1 o 2 passi uniformi.
- Tempo discreto. Nodo j al tempo t:
  - potenziale `v_j(t) = Σ_e w_e · s_i(t−ℓ_e) · 1[U_e(t) < p_e]`, con `p_e = min(1, κ w_e)`;
  - scarica `s_j(t) = 1[v_j(t) ≥ θ] OR (impulso esterno con probabilità h)`;
  - θ = 1, nessuna memoria (λ = 0), nessuna refrattarietà: il modello è **monotono**.
- Pesi sotto soglia: servono k* = ⌈θ/w⌉ trasmissioni simultanee.
- **Concrezione:** se il canale e = (i → j, ℓ) ha trasmesso (`s_i(t−ℓ) = 1` e `U_e < p_e`) e j ha scaricato senza impulso proprio, allora `w_e ← w_e + η (w_max − w_e)`; inoltre a ogni passo c'è l'erosione `w_e ← w_e − δ (w_e − w0)`. Si ha w_max < θ, quindi nessun canale da solo diventa sufficiente.

## 3. Misura

- **Evento:** `e = (n, t)` con `s_n(t) = 1` e senza impulso proprio.
- **Antenati attivi** `C_H(e)`: le coppie (i, τ) attive con τ ∈ [t−H, t−1] da cui parte una catena di trasmissioni **riuscite** che arriva a (n, t).
- **Sufficienza di S ⊆ C_H(e):** si risimula la finestra usando gli **stessi esiti di trasmissione osservati**. Gli elementi di S sono forzati attivi; gli altri elementi di C_H scaricano solo se i loro ingressi bastano, perché il loro impulso esterno viene tolto. S è sufficiente se (n, t) scarica.
- **Rete di cogenza:** S sufficiente e minimale per inclusione. Sovradeterminato = più di una rete minimale. Il conteggio è esatto, per enumerazione di tutti i sottoinsiemi, per |C_H| ≤ 14 (esclusi ≤ 0,2% degli eventi, al massimo 2,7%).
- **Statistica:** differenza della quota di eventi sovradeterminati tra due bracci, stratificata per |C_H| (strati 1, 2, 3, 4, 5–6, 7–14, pesi dagli strati del braccio di riferimento).
- **Parità di attività:** in ogni braccio il tasso h dell'impulso esterno è calibrato con il metodo delle secanti in modo che il tasso di scarica coincida con quello del controllo sullo stesso grafo (scarti tipici < 1%).

## 4. Risultati (tutti pre-registrati con hash prima dell'esecuzione, salvo dove indicato)

Regime di base: N = 60, DEG = 8, w0 = 0,55, κ = 0,6, w_max = 0,95, h0 = 0,04, δ = 0,001, T = 40.000, H = 3, k* = 2; η = 0,1 nel braccio con concrezione. Nulli: 500 estrazioni in cui entrambi i bracci hanno η = 0 e il secondo è calibrato come il braccio trattato.

| Test | Confronto | Valore | Soglia 97,5% del nullo | Esito |
|---|---|---|---|---|
| Replica 1 (grafi nuovi) | concrezione − controllo | +0,0118 | +0,0077 | sostenuta |
| Replica 2 (N = 100, DEG = 6, w0 = 0,65, κ = 0,7, h0 = 0,05) | idem | +0,0093 | +0,0070 (p ≈ 0,01) | sostenuta |
| Controllo con rinforzo uniforme | κ alzato per tutti, stessa probabilità media di trasmissione | +0,0005 e +0,0024 | idem | dentro il nullo |
| Confronto diretto | concrezione − rinforzo uniforme | +0,0142 | +0,0059 (0/500) | sostenuto |
| Esplorativo (non pre-registrato) | F (pesi della concrezione congelati) − X (stessi pesi rimescolati) | +0,019 [0,015; 0,024] | bootstrap | — |
| Robustezza (6 condizioni, 40 grafi ciascuna) | F − X, con placebo X2 − X | da +0,009 a +0,014 in 5 condizioni; +0,003 [−0,001; 0,007] in k* = 2, H = 2 | bootstrap + placebo | robusto (regola: ≥ 5/6) |

Robustezza nel dettaglio: H ∈ {2, 3, 5} × k* ∈ {2, 3}. Per k* = 3: w0 = 0,36, κ = 1,6, w_max = 0,49, h0 = 0,08. Il placebo è dentro lo zero in tutte le condizioni.

Grandezza: circa +1 punto su una base del 12–39% di eventi sovradeterminati. Tra gli eventi sovradeterminati solo il 12–14% ha più ingressi diretti riusciti del necessario: l'aumento è soprattutto nelle reti alternative "di profondità".

## 5. Risultati negativi (da tenere nel quadro)

- **Concrezione con conservazione** (il deposito su un canale è tolto agli altri ingressi dello stesso nodo), senza memoria: +0,0061, sotto la soglia (p 0,058).
- **Con memoria del potenziale** (`u(t) = λ u(t−1)(1 − s(t−1)) + I(t)`, λ = 0,8, azzeramento dopo la scarica):
  - con concrezione additiva il sistema è bistabile (o i pesi non si muovono, o va in saturazione), con o senza refrattarietà: non testabile;
  - con conservazione, η = 0,1: −0,0063, dentro il nullo;
  - con conservazione, η = 0,3: −0,016 (sotto il nullo). Scomponendo, è solo uno spostamento verso eventi saturati (insieme vuoto sufficiente), e i pesi rimescolati producono lo stesso: nessun effetto di posizione.
- **Altre previsioni cadute:** inversione delle classi al crescere del guadagno; opacità tra contesti con due ordini casuali come stimatore; salita della risposta alla spinta con il fondo (è solo integrate-and-fire).

## 6. Difetti già noti, che il revisore deve pesare

1. **Ipotesi formata sui dati:** la forma "sovradeterminazione" della congettura è stata scelta dopo un primo giro esplorativo, dove era una misura secondaria.
2. **Controllo mancante, il più importante:** non è stato separato il deposito **sul canale che ha causato** da regole più semplici, come il deposito per **coattività** hebbiana (pre e post attivi, anche senza trasmissione riuscita) o pesi proporzionali al **tasso del presinaptico**. Se una di queste dà lo stesso effetto di posizione, l'affermazione si riduce a "pesi forti dove c'è più traffico".
3. **Robustezza senza nullo da 500:** solo bootstrap sui grafi e un placebo per condizione.
4. **Regimi** per k* = 3 scelti con prove esplorative (tasso e stabilità, non l'effetto).
5. **Generalità:** solo grafi casuali a grado fisso, 60–100 nodi, nessuna topologia reale.
6. **Bibliografia:** circa 8 ricerche mirate. Vicini trovati:
   - degenerazione: Tononi, Sporns, Edelman, PNAS 1999; Edelman e Gally, PNAS 2001;
   - causalità effettiva in reti dinamiche: Albantakis, Marshall, Hoel, Tononi, Entropy 2019; analisi delle catene causali in agenti evoluti (Juel, Comolatti, Tononi, Albantakis, 2019);
   - insiemi minimi sufficienti: Mackie 1965; VanderWeele e Robins; spiegazioni multiple MultEX (Chockler, Kelly, Kroening);
   - ridondanza e apprendimento con la scomposizione parziale dell'informazione (Proca e coll., PLoS Comput Biol 2024);
   - fuga della plasticità hebbiana e necessità di omeostasi (Zenke, Gerstner e coll.).

   Nessuno confronta lo stesso insieme di pesi messo sui canali usati o rimescolato, misurando reti minimali di cause effettive.

## 7. Domande per il revisore

1. **Precedenti:** esiste già, in qualsiasi campo (neuroscienze computazionali, causalità effettiva, affidabilità, reti di flusso, interpretabilità), il risultato del §1 o un suo equivalente? Citare con precisione.
2. **Banalità:** l'effetto è una conseguenza ovvia del modello? Per esempio: i canali usati stanno su catene ad alto traffico, e alzarne la probabilità di trasmissione rende sufficienti gli antenati per costruzione. Se sì, mostrare l'argomento.
3. **Definizione:** la sufficienza con esiti di trasmissione congelati e la minimalità tra livelli diversi (genitore oppure nonno) gonfiano la "sovradeterminazione di profondità" in modo artificiale? Esiste una definizione migliore, per esempio la causalità effettiva di Halpern e Pearl o quella di Albantakis e coll., con cui l'effetto andrebbe ritestato?
4. **Controlli:** quale controllo, oltre al deposito hebbiano per coattività e ai pesi proporzionali al tasso, potrebbe annullare l'effetto?
5. **Statistica:** la calibrazione per parità di tasso, la stratificazione per |C_H| e il bootstrap sui grafi sono adeguati? Ci sono confondimenti (composizione degli eventi, quota di impulsi esterni) non coperti dai controlli uniforme e rimescolato?
6. **Portata:** dato che l'effetto sparisce con la memoria del potenziale, esiste una classe di sistemi reali in cui l'affermazione sia rilevante e misurabile con interventi?

## 8. Materiale disponibile

Codice C dei simulatori (o.c, o2.c, o4.c, o5.c, o6.c, o7.c, o8.c), driver Python, pre-registrazioni con hash, file dei nulli e dei bracci, esiti e registri dei giri di revisione interna (v40–v44). Su richiesta l'autore fornisce i pacchetti. Un revisore con esecuzione di codice dovrebbe prima rifare in modo indipendente il calcolo del §3 su pochi grafi e confrontare i numeri della tabella del §4.
