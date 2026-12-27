# Stillicidio causale — modello esteso: accumulo (L1), concrezione (L2), fasci (L4)

Versione di lavoro, 25 dicembre 2026. Estende la "formalizzazione e novità" (Definizioni 1–7). Stati degli enunciati come nella formalizzazione: **Lemma / Proposizione** = dimostrato qui; **Euristico** = approssimazione motivata; **Congettura** = da testare, con il test indicato. Controlli numerici delle dimostrazioni: verifiche_dimostrazioni.py (non sono prove).

Motivazione (verifica del 25 dicembre): la Definizione 1 non contiene l'accumulo che dà il nome alla teoria (il potenziale non ha memoria e ogni ingresso basta da solo), e non contiene i livelli L2 e L4 dell'idea originaria.

---

## L1. Accumulo

**Definizione 1⁺ (rete con accumulo).** Come la Definizione 1, con tre modifiche:

1. pesi $w_{ij\ell} > 0$ qualsiasi, anche sotto soglia;
2. potenziale con memoria e decadimento $\lambda\in[0,1)$ e azzeramento dopo la scarica:
$$
u_j(t) = \lambda\, u_j(t-1)\,\bigl(1 - s_j(t-1)\bigr) + I_j(t),\qquad
I_j(t) = \sum_{(i,j,\ell)\in E} w_{ij\ell}\, s_i(t-\ell)\,\mathbb{1}[U_{ij\ell}(t) < p_{ij\ell}] + K_j(t) + \sigma_\varepsilon Z_j(t);
$$
3. $s_j(t) = \mathbb{1}[u_j(t)\ge\theta]\cdot\rho_j(t)$, con refrattarietà $\rho_j$ facoltativa.

L'impulso esterno vale almeno $\theta$. Le trasmissioni hanno probabilità $p_{ij\ell}=\min(1,\kappa w_{ij\ell} m_{ij\ell})$ come prima.

**Definizione 3⁺ (antenati con memoria).** Oltre alle regole della Definizione 3, per un evento $e=(n,t)$ sono antenati attivi anche i genitori di $n$ attivi in tempi che portano ingressi a $n$ in $[t-H, t)$, e ricorsivamente i loro antenati. Motivo: con $\lambda>0$ gli ingressi precedenti restano nel potenziale. In $\mathrm{do}(S)$ si tiene fisso lo stato osservato (compreso $u$) al tempo $t-H$.

**Lemma A1 (riduzione).** Con $\lambda=0$, $w_{ij\ell}>\theta$ e impulso $\ge\theta$, la Definizione 1⁺ coincide con la Definizione 1 (a meno della refrattarietà, che in 1⁺ è facoltativa).

*Dimostrazione.* Con $\lambda=0$, $u_j(t)=I_j(t)$. Con pesi e impulso sopra soglia, $u_j(t)\ge\theta$ appena c'è un impulso o una trasmissione riuscita (rumore escluso), come nella Definizione 1. $\square$

**Lemma A2 (monotonia: quando vale e quando no).**
(a) Senza azzeramento (si sostituisce $1-s_j(t-1)$ con 1), senza refrattarietà e con numeri casuali comuni, se $S\subseteq S'$ allora $s^{S}_n(t)\le s^{S'}_n(t)$ ripetizione per ripetizione.
(b) Con l'azzeramento la monotonia può fallire.

*Dimostrazione.* (a) Senza azzeramento $u_j(t)=\sum_{k\ge 0}\lambda^k I_j(t-k)$, somma a coefficienti non negativi. Ogni $I_j$ è non decrescente negli stati dei genitori, con indicatori di trasmissione e rumore identici nelle due ripetizioni accoppiate. Per induzione sul tempo e sull'ordine topologico, come nel Lemma 2, gli stati restano ordinati. La soglia è non decrescente.
(b) Controesempio con $\theta=1$, $\lambda=0{,}9$. Un genitore $i$ trasmette con certezza 0,6 a $n$ ai tempi 1 e 2: $u(1)=0{,}6$, $u(2)=0{,}9\cdot 0{,}6+0{,}6=1{,}14$, quindi $n$ scarica a $t=2$. Si prende la finestra con $t-H<0$, così lo stato di $k$ a $t=0$ viene riestratto; nella ripetizione considerata $k$ non si attiva da solo, e la sua trasmissione verso $n$ riuscirebbe. Si forza in più l'antenato $k$ (attivo a $t=0$ nella storia osservata, quindi in $C_H(e)$ per la Definizione 3⁺), che porta 0,5 a $n$ al tempo 1: $u(1)=1{,}1$, $n$ scarica a $t=1$ e si azzera; $u(2)=0{,}6<1$, e l'evento $(n,2)$ scompare. Con $S=\varnothing\subset S'=\{(k,0)\}$: $s^{S}_n(2)=1>s^{S'}_n(2)=0$. (Verifica numerica: scariche $[0,1]$ contro $[1,0]$.) $\square$

**Conseguenza.** Con l'azzeramento il Corollario 6b (classi in ordine N → R → S al crescere del guadagno) non è più garantito: un guadagno maggiore può far scaricare prima e togliere un evento successivo.

**Proposizione A3 (forma della risposta alla spinta nel caso semplice).** Un passo, $\lambda=0$, nessun rumore, pesi uguali $w$, $k^*=\lceil\theta/w\rceil$ trasmissioni necessarie. Il nodo $n$ ha $b$ genitori di fondo attivi, ognuno trasmette con probabilità $p$; l'antenato $A$ forzato trasmette con probabilità $q$; impulso esterno con probabilità $p_k$. Allora
$$
D(b) = P(\text{evento}\mid\text{spinta},b)-P(\text{evento}\mid\text{nessuna},b) = (1-p_k)\, q\, \Pr[\mathrm{Bin}(b,p)=k^*-1].
$$
- Se $k^*=1$ (pesi sopra soglia): $D(b)=(1-p_k)q(1-p)^b$, strettamente decrescente.
- Se $k^*\ge 2$: $D$ vale 0 per $b<k^*-1$, cresce fino a $b^*=\lfloor (k^*-1)/p\rfloor$ e poi decresce; se $(k^*-1)/p$ è intero, il massimo è raggiunto in $b^*-1$ e $b^*$.

*Dimostrazione.* Con $N_b\sim\mathrm{Bin}(b,p)$ e $X_A\sim\mathrm{Bern}(q)$ indipendenti, l'evento senza impulso è $\{N_b+X_A\ge k^*\}$. Quindi $\Pr[N_b+X_A\ge k^*]-\Pr[N_b\ge k^*]=q\,\Pr[N_b=k^*-1]$. L'impulso entra come "o" indipendente e moltiplica per $1-p_k$. Per $m=k^*-1\ge 1$, $f(b)=\binom{b}{m}p^m(1-p)^{b-m}$ ha rapporto $f(b+1)/f(b)=\frac{(b+1)(1-p)}{b+1-m}$, che è $\ge 1$ se e solo se $b+1\le m/p$. (Verifica numerica: scarto massimo 0,001 tra formula e simulazione in tre casi.) $\square$

**Lettura.** La salita del test del cuore esiste solo con somma sotto soglia ($k^*\ge2$), ed è sempre seguita da una discesa. La posizione del massimo lega il fondo alla profondità della soglia: $b^*\approx(k^*-1)/p$. È la previsione di un integrate-and-fire con sinapsi stocastiche: precisa, ma non distintiva.

**Euristico A4 (somma nel tempo).** Prima di una scarica, un ingresso arrivato $\Delta$ passi prima contribuisce $\lambda^\Delta w$. Il fondo rilevante è quindi pesato per recenza, non contato: $b_\lambda=\sum_\Delta \lambda^\Delta\,(\text{trasmissioni a }{-\Delta})$.

---

## L2. Concrezione

**Definizione 8 (canale efficace).** Al tempo $t$ il canale $e=(i,j,\ell)$ è **efficace** se $s_i(t-\ell)=1$, $U_e(t)<p_e(t)$ e $s_j(t)=1$: ha trasmesso e il ricevente ha scaricato. $E_{\mathrm{eff}}(t)$ è l'insieme dei canali efficaci.

**Definizione 9 (deposito).** I pesi evolvono con tasso di deposito $\eta$ e di erosione $\delta$:
$$
w_e(t+1) = w_e(t) + \eta\,\bigl(w_{\max}-w_e(t)\bigr)\,\mathbb{1}[e\in E_{\mathrm{eff}}(t)] - \delta\,\bigl(w_e(t)-w^0_e\bigr),\qquad 0\le\eta,\delta\le1.
$$
Con $\eta=\delta=0$ si torna a L1. Il deposito avviene dove il flusso si è scaricato: è la stalattite. Il deposito guidato dalla causa effettiva osservata, non dalla semplice coattivazione, distingue questa regola da una regola hebbiana.

**Ipotesi di separazione dei tempi.** Dentro la finestra di un intervento $[t-H,t]$ i pesi restano quelli osservati a $t-H$: la concrezione è lenta rispetto a $H$. Nei test si sceglie $\eta$ in modo che il cambio medio di un peso in $H$ passi resti trascurabile, e lo si dichiara.

**Lemma B1 (i pesi restano limitati).** Se $w^0_e\le w_e(0)\le w_{\max}$, allora $w^0_e\le w_e(t)\le w_{\max}$ per ogni $t$.

*Dimostrazione.* $w_e(t+1)-w^0_e=(1-\delta)(w_e-w^0_e)+\eta(w_{\max}-w_e)\mathbb{1}\ge0$ e $w_{\max}-w_e(t+1)=(1-\eta\mathbb{1})(w_{\max}-w_e)+\delta(w_e-w^0_e)\ge0$, perché tutti i fattori sono non negativi. (Verifica numerica: nessuna violazione su 20.000 traiettorie.) $\square$

**Euristico B2 (i canali usati si rafforzano).** Se il canale $e$ è efficace con frequenza stazionaria $r_e$, il peso medio tende a
$$
w^*_e=\frac{\delta\, w^0_e + \eta\, r_e\, w_{\max}}{\delta+\eta\, r_e},
$$
crescente in $r_e$. Poiché un peso maggiore aumenta la probabilità di trasmissione e quindi $r_e$, la concrezione si autorinforza (dipendenza dal percorso, come nell'urna di Pólya e nei lock-in di Arthur). Approssimazione: ignora la correlazione tra $w_e$ e $r_e$.

**Congettura E (radicamento).** Con $\eta>0$ l'uso dei canali in ingresso a un nodo si concentra nel tempo: l'entropia della distribuzione dei canali efficaci per nodo cala. *Test:* simulazione pre-registrata con $\eta>0$ contro $\eta=0$ a parità di $\sigma$ iniziale.

---

## L4. Fasci

*Nota sul termine (correzione v40).* La struttura che segue è ispirata ai fasci ma non è un fascio: non ci sono mappe di restrizione né una condizione di incollamento in senso tecnico. È una famiglia di scelte locali, e "ostruzione" va letto in questo senso debole.

Sia $\mathcal U=\{U_1,\dots,U_m\}$ una famiglia di contesti (insiemi di nodi). Per un evento $e$ e un contesto $U$, $C_U(e)=\{(i,\tau)\in C_H(e): i\in U\}$.

**Definizione 10 (sezioni locali).** $\Omega_U(e)$ è la famiglia dei sottoinsiemi di $C_U(e)$ sufficienti e minimali rispetto a $C_U(e)$. Una **ricostruzione locale** $T_U(e)$ è il risultato dell'eliminazione greedy (Lemma 3) su $C_U(e)$ con un ordine $\pi_U$ proprio del contesto. È definita se $C_U(e)$ è sufficiente.

**Lemma C1 (le sezioni locali sono le reti visibili).** $\Omega_U(e)=\{S\in\Omega(e): S\subseteq C_U(e)\}$.

*Dimostrazione.* Per $S\subseteq C_U(e)$, essere minimale significa che nessun sottoinsieme proprio di $S$ è sufficiente; i sottoinsiemi propri di $S$ sono gli stessi in $C_U$ e in $C_H$. $\square$

**Definizione 11 (ostruzione all'incollamento).** L'evento $e$ ha un'**ostruzione** se esistono due contesti $U,W$ con ricostruzioni definite, $T_U(e)\ne T_W(e)$ e $T_U(e)\cup T_W(e)\subseteq C_U(e)\cap C_W(e)$: entrambi i contesti vedono entrambe le reti, ma ne scelgono di diverse, quindi nessuna rete globale restringe a entrambe le scelte. L'**opacità** di un regime è la frequenza delle ostruzioni.

**Proposizione C2 (l'ostruzione rileva esattamente la sovradeterminazione).** Sotto monotonia:
(a) se $|\Omega(e)|=1$ non c'è ostruzione (è la Proposizione 5);
(b) ogni $S\in\Omega(e)$ è raggiungibile dalla greedy: basta un ordine che mette prima gli elementi di $C_H(e)\setminus S$;
(c) con due contesti che vedono tutto $C_H(e)$ e ordini indipendenti uniformi, la probabilità di ostruzione è $1-\sum_k\pi_k^2$, dove $\pi_k$ è la probabilità che la greedy restituisca la $k$-esima rete; se $|\Omega(e)|\ge2$ questa probabilità è almeno $\min_k \binom{|C_H(e)|}{|S_k|}^{-1}>0$.

*Dimostrazione.* (b) Durante l'eliminazione degli elementi fuori da $S$ l'insieme corrente contiene $S$, che è sufficiente: per monotonia ogni rimozione lascia un insieme sufficiente, quindi viene fatta. Restano gli elementi di $S$, e nessuno si toglie per minimalità. (c) Gli ordini sono indipendenti, quindi le due scelte sono indipendenti con legge $(\pi_k)$, e la probabilità che coincidano è $\sum_k\pi_k^2\le\max_k\pi_k$. Per (b), $\pi_k\ge\Pr[\text{gli elementi fuori da }S_k\text{ vengono prima}]=\binom{|C_H|}{|S_k|}^{-1}$. Se $|\Omega|\ge2$, $1-\max_k\pi_k\ge\pi_j$ per un $j$ diverso dall'argmax. (Verifica numerica su un evento con reti $\{c\}$ e $\{a,b\}$: $\pi=(2/3,1/3)$, ostruzione 0,444, sopra i limiti.) $\square$

**Lettura.** L'osservazione della formalizzazione (con lo stesso ordine i contesti non rivelano la sovradeterminazione, 0,22% di disaccordi) si risolve: con ordini casuali l'opacità diventa una misura della sovradeterminazione. Senza monotonia (azzeramento, refrattarietà) la parte (b) può fallire, e con essa il Lemma 3: la greedy può non restituire una rete minimale. Nel modello con azzeramento l'opacità misura quindi il disaccordo tra ricostruzioni locali, non la sovradeterminazione (correzione v40).

*Precedenti.* Leggere la sovradeterminazione come pluralità di insiemi minimamente sufficienti è classico (Mackie, condizioni INUS), e ci sono algoritmi che calcolano più spiegazioni minimali sufficienti (Chockler, Kelly e Kroening, MultEX, sulla causalità effettiva di Halpern). Qui di proprio c'è solo l'uso del disaccordo tra greedy con ordini casuali come stimatore, con il suo limite inferiore: un risultato elementare.

**Congettura O (concrezione e sovradeterminazione; dall'idea originaria).** A parità di dimensione e di attività, più concrezione accumulata produce più eventi sovradeterminati, e quindi (Proposizione C2) più ostruzioni. *Esito in simulazione:* nella forma della sovradeterminazione esatta, sostenuta da due repliche pre-registrate in regimi diversi (60 nodi con 8 genitori; 100 nodi con 6 genitori), con concrezione forte, e in entrambe da un controllo con pesi uniformi; forma scelta dopo un primo giro esplorativo. Effetto di circa +1 punto su una base del 22–24%. Vale per grafi casuali senza memoria con k* = 2; il confronto diretto con il rinforzo uniforme è stato poi testato. Confronto diretto pre-registrato contro il rinforzo uniforme: sostenuto (+0,0142, p < 0,002). Nel modello con memoria e concrezione con conservazione: non rilevato, stima negativa (−0,0063); con conservazione ma senza memoria: +0,0061, non rilevato per la regola (p 0,058), circa metà dell'effetto additivo. Entrambi i fattori sembrano contare: la conservazione dimezza l'effetto, la memoria lo cancella. Ultimo tentativo pre-registrato (memoria, conservazione con η = 0,3): esito contrario per la regola, ma il calo è solo uno spostamento verso la saturazione, prodotto allo stesso modo da pesi rimescolati. **Ambito della Congettura O: solo sistemi senza accumulo nel tempo.** Robustezza pre-registrata dell'effetto di posizione (pesi della concrezione nei canali usati contro gli stessi pesi rimescolati) per H ∈ {2, 3, 5} e k* ∈ {2, 3}: positivo in 5 condizioni su 6 (+0,009 / +0,014), nullo in k* = 2, H = 2, mai negativo; placebo sempre a zero. Ricerca bibliografica limitata: nessun precedente diretto trovato. Precedenti da citare: la sovradeterminazione come pluralità di reti minimali è parente della degenerazione (Tononi, Sporns, Edelman 1999; Edelman e Gally 2001); la fuga verso la saturazione con rinforzo è il noto problema della plasticità hebbiana senza omeostasi. Verifica esplorativa: l'effetto richiede che i pesi forti stiano sui canali usati (pesi rimescolati: nessun effetto), ma cade quasi tutto nella sovradeterminazione "di profondità" (reti che sostituiscono una causa con i suoi antenati, ammesse dalla Definizione 5), non nei canali paralleli diretti: la concrezione rende affidabili le catene, così le cause a monte diventano sufficienti. Nella forma dell'opacità a due ordini, non rilevata. Direzione non ovvia: il deposito può creare canali paralleli forti (più sovradeterminazione) oppure un solo canale dominante (meno). *Test:* simulazione pre-registrata, opacità con ordini casuali per $\eta\in\{0,\eta_1,\eta_2\}$ a vari tempi, nel modello senza azzeramento, dove C2 vale. Anche se regge, oggi è testabile solo in simulazione: non è chiaro quale dato reale misuri l'opacità.

---

## Che cosa è nuovo e che cosa no

| Enunciato | Stato | Rispetto alla letteratura |
| --- | --- | --- |
| A1, A2(a), B1, C1 | dimostrati, elementari | strumenti |
| A2(b): l'azzeramento rompe la monotonia | dimostrato con controesempio | effetto noto nei neuroni (scarica anticipata), ma qui ha una conseguenza sulle classi di cogenza |
| A3: risposta a campana col massimo in $(k^*-1)/p$ | dimostrata | integrate-and-fire con sinapsi stocastiche: non distintiva |
| B2: autorinforzo | euristico | Pólya, Arthur, regole hebbiane |
| C2: l'ostruzione rileva la sovradeterminazione | dimostrata, elementare | l'idea di più insiemi minimi sufficienti è classica (Mackie; MultEX); proprio è solo lo stimatore con ordini casuali |
| E: radicamento | congettura | probabile analogo nei modelli di plasticità |
| O: la concrezione fa crescere la sovradeterminazione | sostenuta in simulazione (replica pre-registrata e controllo con pesi uniformi; solo con concrezione forte); con l'opacità a due ordini non rilevata | è la previsione propria dell'idea originaria (L2 × L4) |

Previsioni candidate a essere proprie della teoria: la Congettura O, sostenuta in simulazione, solo con concrezione forte. L'inversione delle classi nel modello con azzeramento non è stata rilevata (nessun calo di 0,1 o più in tre regimi): come previsione distintiva cade. Resta da capire quali dati reali possano misurare la sovradeterminazione.
