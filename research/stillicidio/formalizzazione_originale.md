# Stillicidio causale — formalizzazione e novità

Versione di lavoro, 22 dicembre 2026. Formalizzazione della parte teorica e del suo ponte con l'applicazione alle folle. Ogni enunciato è marcato con il suo stato:

- **Teorema / Lemma / Proposizione:** dimostrato qui, sotto le ipotesi dichiarate.
- **Empirico:** risultato di simulazioni pre-registrate (giri citati).
- **Euristico:** approssimazione motivata, non dimostrata.
- **Congettura:** ipotesi da testare, con il test indicato.

---

## 0. La novità in tre punti

1. **Una definizione di causa del singolo evento, interventistica e con tolleranza, in reti stocastiche a soglia.** La *rete di cogenza* di un evento è un insieme minimale di antenati attivi che, forzati, riproducono l'evento con probabilità almeno $1-\varepsilon$. Rispetto alle definizioni classiche di causa effettiva (Mackie, Halpern–Pearl), che sono deterministiche, qui la sufficienza è probabilistica, misurata per intervento, e dipende dal regime dinamico.
2. **Una scomposizione del "picco alla criticità" in tre fattori.** La frequenza degli eventi con causa interna ricostruibile si scrive esattamente come prodotto di composizione (eventi interni o esterni), non saturazione e affidabilità della trasmissione. In simulazione questi fattori hanno andamenti opposti in $\sigma$. Così un fatto noto in forma aggregata (alla criticità si massimizzano informazione e gamma dinamica) diventa un enunciato sul singolo evento, con un meccanismo esplicito.
3. **La separazione tra esistenza e identificabilità della causa, e la finestra di attribuzione.** L'esistenza di una causa interna sale e poi cade con $\sigma$ (empirico). L'identificabilità da dati osservazionali ha un limite che dipende dall'attività (dimostrato, Proposizione 8). In simulazione (giro 27) la finestra di attribuzione ha il massimo alla criticità, ma la sua forma viene dall'esistenza: un assegnatore osservazionale individua la causa in più di quattro casi su cinque dove esiste, a ogni regime. Oltre la criticità il limite all'attribuzione è ontologico, non epistemico: le cause interne necessarie non ci sono più, mentre quelle che ci sono restano riconoscibili. L'assegnatore però indica chi ha innescato un evento, non chi era necessario: sotto pressione sulle cause di un indicatore le due cose si separano (giro 28).

Queste affermazioni di novità valgono rispetto alla letteratura esaminata (sezione 9) e vanno confermate da una revisione esterna.

---

## 1. Il modello

**Definizione 1 (rete stocastica a soglia).** Una rete è una tupla
$$\mathcal{M} = (V, E, w, \kappa, m, \theta, p_{\text{kick}}, \sigma_\varepsilon)$$
con:

- nodi $V = \{1,\dots,N\}$;
- archi ritardati $E \subseteq V\times V\times\{0,1,2\}$, dove $(i,j,\ell) \in E$ vuol dire che $i$ agisce su $j$ con ritardo $\ell$, e gli archi contemporanei ($\ell=0$) formano un grafo aciclico;
- pesi $w_{ij\ell} > \theta$;
- guadagno $\kappa > 0$ e moltiplicatori $m_{ij\ell} > 0$, con probabilità di trasmissione $p_{ij\ell} = \min(1, \kappa\, w_{ij\ell}\, m_{ij\ell})$;
- soglia $\theta$, probabilità d'impulso esterno $p_{\text{kick}}$, ampiezza del rumore $\sigma_\varepsilon$.

Stato $s(t) \in \{0,1\}^N$. Date variabili indipendenti $U_{ij\ell}(t) \sim \mathcal{U}(0,1)$, $K_j(t) \sim \text{Bernoulli}(p_{\text{kick}})$ e $Z_j(t) \sim \mathcal{N}(0,1)$:

$$
v_j(t) = \sum_{(i,j,\ell)\in E} w_{ij\ell}\, s_i(t-\ell)\, \mathbb{1}[U_{ij\ell}(t) < p_{ij\ell}] + K_j(t) + \sigma_\varepsilon Z_j(t),
$$

$$
s_j(t) = \mathbb{1}[v_j(t) \ge \theta]\cdot \rho_j(t), \qquad \rho_j(t) = \mathbb{1}[s_j(t-1) = 0] \ \ \text{(refrattarietà)}.
$$

L'ordine di aggiornamento entro lo stesso passo segue l'ordinamento topologico degli archi contemporanei.

**Definizione 2 (matrice di ramificazione e rapporto $\sigma$).** $G \in \mathbb{R}_{\ge 0}^{N\times N}$, con $G_{ji} = \sum_{\ell} p_{ij\ell}$, è il numero atteso di attivazioni dirette in $j$ prodotte da un'attivazione di $i$, trascurando refrattarietà e coincidenze. Il **rapporto di ramificazione** usato negli esperimenti è la media delle somme di colonna:
$$\sigma = \frac{1}{N}\sum_{i}\sum_{j} G_{ji}.$$

**Proposizione 1.** Per $G$ non negativa:
$$\min_i \sum_j G_{ji} \ \le\ \rho(G)\ \le\ \max_i \sum_j G_{ji},$$
quindi $\sigma$ e il raggio spettrale $\rho(G)$ coincidono quando le somme di colonna sono uguali, e altrimenti $\sigma$ è una media mentre $\rho(G)$ è il valore che governa la crescita delle cascate.

*Dimostrazione.* È il risultato classico di Perron–Frobenius sui limiti del raggio spettrale tramite somme di riga, applicato a $G^\top$, che ha lo stesso spettro. $\square$

*Nota:* nella teoria il regime è controllato con $\sigma$; nell'applicazione l'indicatore è $\rho(\hat G)$. Le due grandezze vanno tenute distinte.

**Euristico 1 (approssimazione lineare).** Se i pesi superano la soglia ($w > \theta$, quindi ogni trasmissione riuscita attiva il nodo), il rumore è piccolo rispetto a $\theta$ e si trascurano refrattarietà e coincidenze, allora
$$
\Pr[s_j(t)=1 \mid \text{passato}] \approx 1 - (1-p_{\text{kick}})\prod_{(i,j,\ell)}\bigl(1 - p_{ij\ell}\, s_i(t-\ell)\bigr) \approx p_{\text{kick}} + \sum_{(i,j,\ell)} p_{ij\ell}\, s_i(t-\ell),
$$
cioè un processo di Hawkes lineare a tempo discreto (Bernoulli) con nucleo $p$ e componente esterna $p_{\text{kick}}$. L'approssimazione peggiora con l'attività, proprio dove interessa la saturazione.

---

## 2. Antenati, intervento, sufficienza

**Definizione 3 (evento e antenati attivi).** Un evento è una coppia $e = (n,t)$ con $s_n(t)=1$. Fissato un orizzonte $H$, l'insieme degli **antenati attivi** $C_H(e)$ è il più piccolo insieme di coppie $(i,\tau)$ tale che:

- se $(i,n,\ell)\in E$, $s_i(t-\ell)=1$ e $t-\ell \ge t-H$, allora $(i, t-\ell) \in C_H(e)$;
- se $(i,\tau)\in C_H(e)$, $(k,i,\ell)\in E$, $s_k(\tau-\ell)=1$ e $\tau-\ell \ge t-H$, allora $(k,\tau-\ell)\in C_H(e)$.

**Definizione 4 (intervento e sufficienza).** Per $S \subseteq C_H(e)$, $\mathrm{do}(S)$ fissa $s_i(\tau)=1$ per ogni $(i,\tau)\in S$ e risimula la finestra $[t-H, t]$. La storia prima di $t-H$ resta quella osservata; tutto il resto ($U$, $K$, $Z$ e gli stati non forzati) si estrae di nuovo. La **probabilità di sufficienza** è
$$
P_e(S) = \Pr\bigl[s_n(t) = 1 \mid \mathrm{do}(S)\bigr],
$$
e $S$ è **sufficiente** se $P_e(S) \ge 1-\varepsilon$.

In pratica $P_e(S)$ si stima con $R$ ripetizioni usando *numeri casuali comuni*: la ripetizione $r$ usa le stesse estrazioni per ogni insieme $S$.

**Lemma 2 (monotonia senza refrattarietà).** Nel modello senza il fattore di refrattarietà ($\rho_j \equiv 1$), se $S \subseteq S'$ allora, ripetizione per ripetizione con numeri casuali comuni, $s^{S}_n(t) \le s^{S'}_n(t)$. Quindi $\hat P_e(S) \le \hat P_e(S')$ e $P_e(S) \le P_e(S')$.

*Dimostrazione.* Accoppiamento: stesse $U, K, Z$. Per induzione sul tempo e, dentro ogni passo, sull'ordine topologico. Se $s^{S}(\tau') \le s^{S'}(\tau')$ per ogni $\tau' < \tau$ e per i nodi già aggiornati al tempo $\tau$, allora ogni addendo di $v_j(\tau)$ è non decrescente passando da $S$ a $S'$, perché pesi positivi e indicatori di trasmissione identici. La funzione soglia è non decrescente, e i nodi forzati in $S'$ e non in $S$ valgono 1 in $S'$. Quindi $s^{S}_j(\tau) \le s^{S'}_j(\tau)$. $\square$

**Osservazione (refrattarietà).** Con la refrattarietà la monotonia può fallire: forzare $(i,\tau)$ rende $i$ refrattario a $\tau+1$, e può cancellare un'attivazione di $i$ a $\tau+1$ che avrebbe portato all'evento. Gli esperimenti usano il modello con refrattarietà. Nel giro 17, lo 0,07% di disaccordi su reti uniche è compatibile con questa non monotonia e con il rumore di Monte Carlo.

---

## 3. La rete di cogenza

**Definizione 5 (rete di cogenza).** Una **rete di cogenza** di $e$ è un insieme $S \subseteq C_H(e)$ sufficiente e minimale per inclusione: nessun sottoinsieme proprio è sufficiente. Sia $\Omega(e)$ la famiglia di tali insiemi.

**Lemma 3 (l'eliminazione greedy trova una rete minimale).** Sotto monotonia (Lemma 2), se $C_H(e)$ è sufficiente, la procedura "per ogni $c$ in un ordine fissato, togli $c$ se il resto resta sufficiente" restituisce un $S\in\Omega(e)$.

*Dimostrazione.* L'insieme corrente resta sempre sufficiente (invariante). Sia $S$ il risultato e $c \in S$. Quando $c$ è stato esaminato, l'insieme corrente $T \supseteq S$ era tale che $T\setminus\{c\}$ non era sufficiente. Poiché $S\setminus\{c\} \subseteq T\setminus\{c\}$, per monotonia nemmeno $S\setminus\{c\}$ è sufficiente. Quindi $S$ è minimale. $\square$

**Proposizione 4 (partizione degli eventi).** Sotto monotonia, ogni evento appartiene esattamente a una di tre classi:

| Classe | Condizione | Lettura |
| --- | --- | --- |
| $\mathcal{N}$ (nessuna rete) | $C_H(e)$ non sufficiente | Gli antenati interni non bastano: tipicamente evento da impulso esterno o da trasmissione poco affidabile |
| $\mathcal{S}$ (saturato) | $\emptyset$ sufficiente | L'evento avverrebbe comunque: sovradeterminazione completa |
| $\mathcal{R}$ (rete non vuota) | $C_H(e)$ sufficiente, $\emptyset$ no | Esiste una causa interna minimale non vuota |

*Dimostrazione.* Per monotonia, se $\emptyset$ è sufficiente lo è anche $C_H(e)$: quindi $\mathcal{N}$ e $\mathcal{S}$ sono disgiunte. $\mathcal{R}$ è il complemento della loro unione. In $\mathcal{R}$, per il Lemma 3 esiste $S\in\Omega(e)$, ed è non vuoto perché $\emptyset$ non è sufficiente. $\square$

**Definizione 6 (sovradeterminazione).** Un evento in $\mathcal{R}$ è **sovradeterminato** se $|\Omega(e)| > 1$.

**Proposizione 5 (unicità implica accordo tra contesti).** Sia $U \subseteq V$ un contesto e $C_U = \{(i,\tau)\in C_H(e) : i \in U\}$. Sotto monotonia, se $\Omega(e) = \{S^*\}$, allora ogni contesto con $C_U$ sufficiente restituisce, con l'eliminazione greedy, esattamente $S^*$.

*Dimostrazione.* Per il Lemma 3 applicato a $C_U$, il risultato $T$ è minimale tra i sottoinsiemi sufficienti di $C_U$. È minimale anche in $C_H(e)$, perché i suoi sottoinsiemi stanno in $C_U$. Quindi $T \in \Omega(e) = \{S^*\}$. $\square$

**Osservazione (il viceversa è falso).** Se $|\Omega(e)|>1$ ma tutti i contesti usano lo stesso ordine di eliminazione, due contesti che contengono entrambe le reti trovano la stessa. Empiricamente (giro 17) i contesti sono in disaccordo nello 0,22% degli eventi sovradeterminati: il confronto tra contesti non rivela la sovradeterminazione. È la ragione per cui l'incollaggio di viste locali non è stato adottato come strumento.

---

## 4. Scomposizione della frequenza delle reti

Siano, per un regime $\sigma$:

- $\pi_E(\sigma) = \Pr[e \text{ endogeno}]$, dove l'evento è endogeno se $v_n(t) - K_n(t) \ge \theta$, cioè se il potenziale supera la soglia anche senza impulso esterno;
- $\pi_S(\sigma) = \Pr[e\in\mathcal{S} \mid \text{endogeno}]$;
- $B(\sigma) = \Pr[e\in\mathcal{R} \mid \text{endogeno}, e\notin\mathcal{S}]$;
- $\Phi(\sigma) = \Pr[e\in\mathcal{R}]$.

**Proposizione 6 (identità di scomposizione).**
$$
\Phi(\sigma) = \pi_E(\sigma)\,\bigl(1-\pi_S(\sigma)\bigr)\,B(\sigma) \;+\; \bigl(1-\pi_E(\sigma)\bigr)\,\Pr[e\in\mathcal{R}\mid \text{esogeno}].
$$
*Dimostrazione.* Probabilità totali sulla partizione endogeno/esogeno e, tra gli endogeni, saturato/non saturato, notando che $\Pr[e\in\mathcal{R}\mid \text{endogeno}, e\in\mathcal{S}] = 0$ per la Proposizione 4. $\square$

**Empirico (giri 13 e 14, reti di 20 nodi, soglia 0,5).**

| $\sigma$ | 0,5 | 0,85 | 1 | 1,15 | 2 |
| --- | --- | --- | --- | --- | --- |
| $\pi_E$ | 0,48 | 0,78 | 0,87 | 0,92 | 0,99 |
| $\pi_S$ | 0,00 | 0,03 | 0,15 | 0,34 | 0,94 |
| $B$ | 0,05 | 0,48 | 0,55 | 0,55 | 0,46 |

- $\pi_E$ e $\pi_S$ crescono con $\sigma$; $B$ cresce da 0,5 a 1.
- Il prodotto ha un massimo vicino a 1: è il "picco" di T3.
- La salita di $B$ tra $\sigma = 0{,}5$ e $\sigma = 1$ regge con soglie di sufficienza da 0,3 a 0,7 (giro 14): +0,44, +0,53 e +0,25, tutte con intervallo sopra zero.
- Il calo oltre la criticità è dovuto soprattutto a $\pi_S$ (saturazione); il residuo in $B$ è incerto (70 e 28 eventi).

**Euristico 2 (meccanismo dei fattori).** Per un evento con un solo antenato diretto $c$ con probabilità di trasmissione $q$, e probabilità di fondo $p_{\text{bg}} = P_e(\emptyset)$:
$$
P_e(\{c\}) \approx 1 - (1-q)(1-p_{\text{bg}}).
$$
- $B$ cresce con $\sigma$ perché $q \propto \kappa$ cresce e supera $1-\varepsilon$ (affidabilità).
- $\pi_S$ cresce perché $p_{\text{bg}}$, che aumenta con l'attività, supera $1-\varepsilon$ (saturazione).

Una previsione costruita così sovrastima la sovradeterminazione osservata del 30–50% a $\sigma=1$ (giro 19): è un'approssimazione grossolana, non un modello che si adatta ai dati.

**Stato di T3, formulato con questi simboli.** $B(1) > B(0{,}5)$ per soglie in $[0{,}3;\,0{,}7]$ (**empirico**, robusto). $\Phi$ ha un massimo vicino a $\sigma = 1$ (**empirico**). Il calo di $\Phi$ per $\sigma > 1$ è dominato da $\pi_S$ (**empirico**, giro 13). La crescita di $|\Omega|$ con $\sigma$ non è distinguibile da un effetto della definizione di sufficienza (giri 17–19).

### 4.1 Il meccanismo dimostrato nel caso semplice

**Ipotesi (modello OR).**
- (A1) Nessuna refrattarietà: $\rho_j \equiv 1$.
- (A2) Nessun rumore: $\sigma_\varepsilon = 0$.
- (A3) Pesi sopra soglia: $w_{ij\ell} > \theta$, e impulso unitario $\ge \theta$.
- I moltiplicatori $m$ sono fissati.

Sotto (A2) e (A3) un nodo si attiva se e solo se riceve un impulso o almeno una trasmissione riuscita da un vicino attivo: la soglia diventa un "o" logico.

Per un evento $e=(n,t)$, una storia osservata $h$ prima di $t-H$ e un insieme $S\subseteq C_H(e)$, sia $P_e(S;\kappa)$ la probabilità di sufficienza della Definizione 4 calcolata con guadagno $\kappa$. La storia, l'insieme $S$ e l'evento restano fissati: varia solo $\kappa$.

**Proposizione 6a (monotonia nel guadagno).** Sotto (A1)–(A3), per ogni $S$ la funzione $\kappa \mapsto P_e(S;\kappa)$ è non decrescente.

*Dimostrazione.* Accoppiamento con le stesse variabili $U$ e $K$ per ogni $\kappa$. L'indicatore di trasmissione $\mathbb{1}[U_{ij\ell}(\tau) < \min(1,\kappa w_{ij\ell} m_{ij\ell})]$ è non decrescente in $\kappa$. Sotto (A2) e (A3), $s_j(\tau)$ è l'"o" di $K_j(\tau)$ e delle trasmissioni riuscite dai nodi attivi, quindi è una funzione non decrescente degli stati precedenti e degli indicatori di trasmissione. Per induzione sul tempo e, dentro ogni passo, sull'ordine topologico, come nel Lemma 2, $s^{\kappa}_j(\tau) \le s^{\kappa'}_j(\tau)$ per $\kappa\le\kappa'$, ripetizione per ripetizione. Passando alle frequenze si ottiene la tesi. $\square$

**Corollario 6b (ogni evento attraversa le classi in ordine).** Siano $\tau = 1-\varepsilon$,
$$
\kappa_R(e) = \inf\{\kappa : P_e(C_H(e);\kappa) \ge \tau\}, \qquad \kappa_S(e) = \inf\{\kappa : P_e(\emptyset;\kappa)\ge\tau\}.
$$
Allora $\kappa_R(e) \le \kappa_S(e)$, e la classe dell'evento al variare di $\kappa$ è:

| Guadagno | Classe |
| --- | --- |
| $\kappa < \kappa_R(e)$ | $\mathcal{N}$ (nessuna rete) |
| $\kappa_R(e) \le \kappa < \kappa_S(e)$ | $\mathcal{R}$ (rete non vuota) |
| $\kappa \ge \kappa_S(e)$ | $\mathcal{S}$ (saturato) |

La classe $\mathcal{R}$ può mancare se $\kappa_R = \kappa_S$.

*Dimostrazione.* Per il Lemma 2, $P_e(\emptyset;\kappa)\le P_e(C_H(e);\kappa)$ per ogni $\kappa$, quindi $\kappa_R\le\kappa_S$. Per la Proposizione 6a, entrambe le probabilità sono non decrescenti in $\kappa$, quindi le soglie si attraversano una volta sola. La Proposizione 4 fa il resto. $\square$

**Corollario 6c (salita e discesa di $B$).** Si fissi una distribuzione $\nu$ dei contesti (evento, storia, insieme degli antenati) che non dipende da $\kappa$. Allora
$$
B(\kappa) = \frac{\nu\{\kappa_R \le \kappa < \kappa_S\}}{\nu\{\kappa < \kappa_S\}}.
$$
1. **Salita.** Su un intervallo $[\kappa_1,\kappa_2]$ in cui $\nu\{\kappa_S \le \kappa_2\} = 0$ (nessun evento saturato), $B(\kappa) = \nu\{\kappa_R\le\kappa\}$ è una funzione di ripartizione, quindi non decrescente.
2. **Discesa.** Quando $\kappa$ supera $\kappa_S$ di alcuni contesti, questi lasciano sia il numeratore sia il denominatore. Erano tutti in $\mathcal{R}$, perché $\kappa_R\le\kappa_S\le\kappa$. Quindi la saturazione può far scendere $B$ anche se nessun contesto torna indietro.

*Dimostrazione.* La formula viene dal Corollario 6b e dalla definizione di $B$ (sezione 4). Il punto 1 segue perché il denominatore vale 1 sull'intervallo. Il punto 2 segue dal fatto che, per $\kappa < \kappa'$, gli eventi che passano a $\mathcal{S}$ tra $\kappa$ e $\kappa'$ appartengono a $\mathcal{R}$ in $\kappa$. $\square$

**Che cosa spiega e che cosa no.**
- Il Corollario 6c dà il meccanismo di T3: salendo, i contesti passano da "nessuna rete" a "rete"; oltre la soglia la saturazione toglie proprio i contesti con rete. È la scomposizione osservata nel giro 13: salita dinamica a destra, calo dovuto soprattutto alla saturazione.
- **Non dimostra** il risultato empirico, per tre ragioni:
  - negli esperimenti la distribuzione dei contesti cambia con $\kappa$: storia, attività e moltiplicatori $m$ della fase di rodaggio;
  - il modello usato ha refrattarietà e rumore, quindi non soddisfa (A1)–(A2);
  - la salita richiede assenza di saturazione, che negli esperimenti vale solo in modo approssimato ($\pi_S$ tra 0 e 0,03 a $\sigma$ 0,5–0,85).

  Lo scarto tra la proposizione e il modello usato si misura con il controllo descrittivo della sezione 4.2.

**Esempio in forma chiusa, stima per difetto.** Sotto (A1)–(A3), $P_e(C;\kappa) \ge \max_i q_i$, dove $q_i=\min(1,\kappa w_i m_i)$ sono le probabilità di trasmissione dei genitori diretti attivi. Quindi $\kappa_R \le \tau/\max_i(w_i m_i)$. Senza saturazione, con un solo genitore, $m=1$ e $w\sim\mathcal U(0{,}6;\,1{,}2)$:
$$
B(\kappa) \ \ge\ \min\Big\{1,\ \max\Big\{0,\ \tfrac{1{,}2 - \tau/\kappa}{0{,}6}\Big\}\Big\}.
$$
Con $\sigma\approx 2{,}25\,\kappa$ (2,5 archi per nodo, peso medio 0,9) e $\tau=0{,}5$, il limite vale 0 a $\sigma=0{,}5$ e circa 0,13 a $\sigma=1$. I valori osservati sono 0,05 e 0,55. Il limite è rispettato ma lasco: gli eventi hanno più genitori e antenati indiretti, e i moltiplicatori arrivano a 1,5.

### 4.2 Controllo e robustezza (giri 20–21 e controllo 6a)

- **Controllo della Proposizione 6a** (pre-registrato, 10 grafi per variante, 300 eventi, guadagno da 0,6 a 1,6 volte): nel modello OR nessuna violazione, che è un controllo di coerenza tra codice e dimostrazione, non una prova indipendente. Nel modello dei giri $P_e(C)$ non è monotona in 89 eventi su 300, $P_e(\emptyset)$ in 58, e l'ordine delle classi è violato in 19 (6%): rumore Monte Carlo e refrattarietà non sono separati. La proposizione descrive il modello dei giri solo in modo approssimato.
- **Robustezza del lato subcritico di T3** (**empirico**): $B(1)-B(0{,}5)>0$ con limite inferiore sopra zero a N = 80 con soglie 0,3, 0,5 e 0,7 (giro 20; a N = 160 descrittivo, +0,52), e a N = 20 con hub in uscita e reti modulari (giro 21), a grado medio e orizzonte fissi.
- **Pressione verso un indicatore** (giri 22–23, sezione 7.1): aumento piccolo della criticità strutturale; l'attribuibilità all'indicatore cala senza arco.

---

## 5. Dal modello all'osservazione: processi di Hawkes

Nell'applicazione non si interviene sul sistema: si osservano eventi datati. Si usa un processo di Hawkes multivariato su $d$ componenti (zone):
$$
\lambda_i(t) = \mu_i(t) + \sum_{j=1}^d \sum_{l:\, j_l=j,\ t_l<t} \phi_{ij}(t - t_l), \qquad \phi_{ij}(\tau) = \alpha_{ij}\beta_{ij} e^{-\beta_{ij}\tau}, \qquad G = [\alpha_{ij}].
$$

**Proposizione 7 (intensità media e criticità).** Se $\mu_i(t) \equiv \bar\mu_i$ e $\rho(G)<1$, il processo stazionario ha intensità media
$$
\Lambda = (I - G)^{-1}\bar\mu = \sum_{k\ge 0} G^k \bar\mu,
$$
e, se $\bar\mu$ ha componente positiva sull'autovettore di Perron, $\|\Lambda\| \to \infty$ come $(1-\rho(G))^{-1}$ per $\rho(G)\uparrow 1$.

*Dimostrazione.* Prendendo l'attesa dell'equazione di intensità in regime stazionario: $\Lambda = \bar\mu + G\Lambda$. Con $\rho(G)<1$ la serie di Neumann converge. Per $G$ non negativa irriducibile con vettore di Perron $u$ e $\rho = \rho(G)$, la componente di $\bar\mu$ lungo $u$ è moltiplicata per $\sum_k \rho^k = (1-\rho)^{-1}$. $\square$

---

## 6. Identificabilità della causa

Per l'evento $k$ nella componente $i_k$ al tempo $t_k$, la **distribuzione di parentela** è
$$
p_{k,0} = \frac{\mu_{i_k}(t_k)}{\lambda_{i_k}(t_k)}, \qquad p_{k,l} = \frac{\phi_{i_k j_l}(t_k-t_l)}{\lambda_{i_k}(t_k)}\quad (t_l < t_k),
$$
e somma a 1. Leggibilità al livello dell'evento genitore: $r^{\text{ev}}_k = \max\{p_{k,0}, \max_l p_{k,l}\}$. Leggibilità al livello della zona: $r_k = \max_z P_k(z)$, con $P_k(\text{esterno}) = p_{k,0}$ e $P_k(z) = \sum_{l: j_l = z} p_{k,l}$.

**Proposizione 8 (limite di identificabilità).** Sia $\phi_i^{\max} = \max_j \alpha_{ij}\beta_{ij}$. Allora
$$
r^{\text{ev}}_k \ \le\ \frac{\max\{\mu_{i_k}(t_k),\ \phi_{i_k}^{\max}\}}{\lambda_{i_k}(t_k)}.
$$
A livello di zona, con $c_0 = \mu_{i_k}(t_k)$, $c_z = \sum_{l: j_l=z}\phi_{i_k z}(t_k-t_l)$ e $m_k$ il numero di sorgenti con $c>0$:
$$
\frac{1}{m_k} \ \le\ r_k = \frac{\max_z c_z}{\sum_z c_z} \ \le\ 1,
$$
e $r_k = 1/m_k$ se e solo se i contributi delle sorgenti attive sono uguali.

*Dimostrazione.* $\phi_{ij}(\tau) \le \alpha_{ij}\beta_{ij} \le \phi_i^{\max}$ per $\tau\ge 0$, e $\lambda_{i_k}(t_k)$ è la somma di tutti i contributi, da cui la prima disuguaglianza. Per la seconda: il massimo di una distribuzione su $m_k$ elementi positivi è almeno la media $1/m_k$, con uguaglianza solo per distribuzione uniforme. $\square$

**Corollario 9.** In regime stazionario con $\rho(G)\uparrow 1$, per la Proposizione 7 l'intensità tipica cresce come $(1-\rho)^{-1}$. Il limite della Proposizione 8 sull'identificazione dell'evento genitore scala quindi come $(1-\rho)$: vicino alla criticità il singolo genitore diventa non identificabile. A livello di zona l'identificabilità resta finché una sorgente domina, e scende verso $1/m_k$ quando più zone contribuiscono in modo simile, come accade in saturazione. *(La scala è sull'intensità tipica: è un limite, non una stima dell'attesa di $r$.)*

---

## 7. La finestra di attribuzione

**Definizione 7.** Per un regime $\sigma$ e una soglia di confidenza $c$, l'**attribuibilità** è
$$
\mathcal{A}(\sigma) = \underbrace{\Pr[\text{esiste una causa interna}]}_{\text{esistenza}} \times \underbrace{\Pr[r_k \ge c \mid \text{esiste}]}_{\text{identificabilità}}.
$$
Nel modello a soglia l'esistenza è $\Phi(\sigma)$ (sezione 4). L'identificabilità si misura sui dati osservati stimando un processo di Hawkes e confrontando la sorgente più probabile con quella vera.

**Congettura W (finestra).** Esiste un intervallo $[\sigma_1, \sigma_2]$, con $\sigma_2 \lesssim 1$, in cui $\mathcal{A}$ è massima. Sotto $\sigma_1$ le cause interne mancano: gli eventi sono esterni o le trasmissioni inaffidabili. Sopra $\sigma_2$ le cause esistono ma non si identificano (Proposizione 8) e poi si saturano (sezione 4).

Motivazione: esistenza crescente (empirico, sezione 4) e identificabilità decrescente con l'attività (Proposizione 8, Corollario 9).

**Come falsificarla.** Si usa il simulatore A della fase 1: rete a soglia sul grafo delle zone, con il genitore realizzato noto per ogni evento. Per ogni $\sigma$ si stimano $\Phi$, poi un processo di Hawkes sugli eventi osservati, e la quota di eventi con $r_k \ge c$ e sorgente corretta. Criteri da pre-registrare:

- **falsificata** se l'attribuzione corretta è massima a $\sigma \ge 1{,}15$, o se non varia con $\sigma$;
- **sostenuta** se ha un massimo interno con limite inferiore dell'intervallo, rispetto agli estremi, sopra zero.

**Attenzione al ponte.** L'esistenza è definita per intervento nel modello; l'identificabilità per stima osservazionale. Che la sorgente Hawkes più probabile coincida con l'antenato che appartiene alla rete di cogenza è un'ipotesi che il simulatore A permette di misurare: va misurata, non assunta.

---

### 7.1 Stato della Congettura W rispetto alla pressione (giri 22–24)

Nel giro 22 la pressione verso un indicatore X sposta capacità verso gli archi che producono X, a capacità in uscita costante per nodo. Il raggio spettrale sale di +0,044 [0,010; 0,078], mentre una concentrazione uguale in direzione casuale lo abbassa (−0,042): è un aumento piccolo della criticità strutturale. L'attribuibilità di un figlio Y a X passa da 0,023 a 0,053 e torna a 0,024, ma la salita ha limite inferiore −0,002: l'arco non è confermato. Il disegno parte da $\sigma_0 = 0{,}7$ e non arriva alla saturazione (al più 1,3% di eventi saturi), quindi non poteva confermare l'arco nel senso del Corollario 6c. Il disegno è vicino al Goodhart causale di Manheim e Garrabrant, dove un intervento estremo può rendere meno di uno moderato: l'arco come tale ha quindi un precedente, e il contributo possibile è il suo meccanismo (la saturazione).

**Giro 23.** Partendo vicino e oltre la criticità l'arco non compare. Con guadagno aggiunto sugli antenati di X ($\sigma_0 = 0{,}85$) l'attribuibilità scende da 0,079 a 0,043 ($A(1)-A(0) = -0{,}037$ [$-0{,}054$; $-0{,}021$]). Lo stesso guadagno su archi casuali la fa salire a 0,125. Con la ridistribuzione da $\sigma_0 = 1{,}5$ scende da 0,192 a 0,075; qui però le probabilità tagliate a 1 fanno perdere capacità ($\sigma$ da 1,50 a 1,18), un punto aperto. Il calo avviene quasi tutto prima della saturazione (al più 6,3% di eventi saturi), mentre l'attività dell'obiettivo nel braccio additivo quasi raddoppia. La pressione verso un indicatore erode dunque da subito il suo ruolo causale per l'obiettivo, che si stacca dall'indicatore senza peggiorare: è il disaccoppiamento del Goodhart causale, non l'arco della Congettura W. La congettura nella forma "pressione = aumento di $\kappa$" non regge per l'attribuibilità all'indicatore. Il meccanismo probabile è la ridondanza delle vie verso l'obiettivo.

**Giro 24.** Scomponendo $A$ = (X tra le cause) × (X necessario quando compare), la necessità di X scende da 0,70 a 0,17 ($-0{,}53$ [$-0{,}63$; $-0{,}42$]). A pari attività di X, ottenuta con impulsi esterni senza toccare l'accoppiamento, l'attribuibilità resta 0,092 contro 0,037 ($-0{,}056$ [$-0{,}087$; $-0{,}026$]) e X resta necessario in due casi su tre. Il calo non dipende da quanto si attiva l'indicatore ma da come lo si fa attivare: scaldare la rete a monte di X apre altre vie verso l'obiettivo e rende X ridondante. È compatibile con il Goodhart da causa comune, senza dimostrarlo, perché l'origine delle vie alternative non è misurata. La ridondanza è in parte attesa dal disegno; la parte informativa è il confronto con il nullo calibrato.

**Giro 25.** Corretta la perdita di capacità (ridistribuzione che conserva la somma delle probabilità tagliate per nodo), oltre la criticità l'attribuibilità cala ancora, da 0,158 a 0,050 ($-0{,}108$ [$-0{,}179$; $-0{,}036$]), e l'obiettivo si scalda: saturazione $+0{,}245$, attività $+0{,}053$. Il raffreddamento del giro 23 era un artefatto.

**Formulazione.** In questi modelli, a parità di attività dell'indicatore, l'attribuibilità dell'obiettivo all'indicatore dipende dalla via con cui l'indicatore viene spinto. Le pressioni che passano per le sue cause la erodono; quelle esterne la conservano.

---

### 7.2 Test dell'assegnatore (giri 26 e 27)

Un Hawkes discreto (ritardi 0–2, EM sulle sole attivazioni) attribuisce ogni evento alla sorgente più probabile; la verità è una rete di cogenza minimale per intervento. Con $c=0{,}5$:

| $\sigma$ | 0,5 | 0,7 | 0,85 | 1 | 1,15 | 1,5 |
| --- | --- | --- | --- | --- | --- | --- |
| Esistenza ($\Phi$) | 0,008 | 0,048 | 0,151 | 0,311 | 0,435 | 0,422 |
| Identificabilità | 0,50 | 0,70 | 0,75 | 0,75 | 0,73 | 0,68 |
| $\mathcal{A}$ (Definizione 7) | 0,004 | 0,034 | 0,113 | 0,232 | 0,319 | 0,288 |

Esiti pre-registrati: $\mathcal{A}$ SALITA ($\mathcal{A}(1{,}5)-\mathcal{A}(0{,}5) = +0{,}284$ [0,262; 0,307]); identificabilità CALA ($-0{,}069$ [$-0{,}132$; $-0{,}005$]), come prevede la Proposizione 8, con effetto piccolo. **Stato della Congettura W:** nella forma con $\sigma_2 \lesssim 1$ non è sostenuta. L'identificabilità resta intorno a 0,7–0,75 tra 0,7 e 1,15, quindi l'attribuibilità segue soprattutto l'esistenza. Il bordo superiore della finestra non è stato raggiunto: a $\sigma = 1{,}5$ è saturo il 27% degli eventi, con moltiplicatori 1. Il valore a 1,15 supera quello a 1,5, ma solo come dato descrittivo. La verità usa una sola rete minimale, e questo può abbassare l'identificabilità ai $\sigma$ alti.

---

**Giro 27, disegno completo.** Il disegno aggiunge il rodaggio con retroazione, porta la griglia da $\sigma = 0{,}7$ a 2,5 (saturazione dallo 0,2% al 98,6%) e usa come verità l'appartenenza ad almeno una rete minimale, che è un limite inferiore.

| $\sigma$ | 0,7 | 0,85 | 1 | 1,15 | 1,3 | 1,5 | 2 | 2,5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Esistenza | 0,167 | 0,357 | 0,425 | 0,321 | 0,198 | 0,107 | 0,024 | 0,007 |
| Identificabilità | 0,88 | 0,88 | 0,88 | 0,85 | 0,81 | 0,84 | 0,84 | 0,82 |
| $\mathcal{A}$ | 0,146 | 0,313 | 0,375 | 0,272 | 0,160 | 0,090 | 0,020 | 0,006 |

Esiti pre-registrati: $\mathcal{A}$ ARCO ($+0{,}229$ [0,194; 0,267], massimo a $\sigma = 1$ in tutti i ricampionamenti). Identificabilità INDECISA ($-0{,}036$ [$-0{,}098$; $0{,}020$]).

**Stato della Congettura W.** La finestra con massimo interno esiste, alla criticità, ma non per il meccanismo congetturato: l'identificabilità non cala in modo distinguibile, e la forma viene dall'esistenza, il cui arco era già noto da T3. La Proposizione 8 resta vera come limite, ma in questo modello il limite non morde. Il rapporto stimato dall'assegnatore resta a 1 oltre la criticità: è il limite del modello di Hawkes lineare stazionario.

---

### 7.3 Innesco e necessità (giri 28–30)

Sui bracci del giro 24, con l'assegnatore del giro 26, si confrontano tre condizioni: nessuna pressione, spinta per le cause dell'indicatore e spinta esterna sull'indicatore.

| | Senza pressione | Spinta per le cause | Spinta esterna |
| --- | --- | --- | --- |
| Quota esterna di X stimata | 0,123 | 0,039 | 0,542 |
| Attribuibilità di Y a X osservata | 0,361 | 0,489 | 0,574 |
| Attribuibilità di Y a X vera (necessità) | 0,091 | 0,036 | 0,090 |

L'assegnatore separa i due tipi di spinta (AUC 0,999). Il verdetto è in gran parte atteso dal disegno ed è un punto aperto. A pari attività, l'attribuibilità osservata segue l'ordine dei bracci di quella vera. Nel tempo, però, con la spinta per le cause, l'attribuibilità osservata sale di $+0{,}128$ mentre quella vera scende di $-0{,}054$.

**Osservazione (innesco contro necessità).** Le responsabilità di Hawkes $p_{k,l}$ stimano quale attivazione ha innescato l'evento $k$, cioè la genealogia. La necessità chiede invece se, tolta quell'attivazione, l'insieme restante sia ancora sufficiente: $P_e(C\setminus\{c\}) < \tau$. Le due cose coincidono se l'evento ha un solo antenato sufficiente. Divergono quando $|\Omega(e)|>1$, cioè con la ridondanza. Per questo un'attribuzione osservata non può, da sola, rilevare il Goodhart da causa comune. Il segnale osservabile in questo disegno è il calo della quota esterna dell'indicatore.

**Giro 29, test onesto.** La verità è per grafo, per intervento: perdita di ruolo causale se la necessità di X cala di almeno 0,2. Le condizioni sono miste (cause, esterna non calibrata, archi casuali, misto), con due regimi e 840 corse. L'allerta combinata, somma dei ranghi di attribuzione in salita e quota esterna in calo, dà AUC 0,692 [0,633; 0,748]: INDECISO, sotto la soglia di 0,7. L'attribuzione osservata da sola è al caso (AUC 0,516). Il calo della quota esterna da solo, confronto secondario, dà AUC 0,722 [0,682; 0,764]. Le etichette per grafo sono rumorose: il 17–21% delle coppie risulta positivo anche con la sola spinta esterna, e il tetto dell'AUC non è stimato. Conclusione: l'osservazione dell'innesco non serve a riconoscere la perdita di ruolo causale; la composizione esterna/interna delle attivazioni dell'indicatore porta un segnale moderato, da confermare.

**Giro 30, conferma.** La soglia è stata calibrata prima su casi nulli: deviazione standard nulla 0,168, 5° percentile −0,44, soglia −0,45. La verità è più precisa: $T = 4000$, 150 eventi, affidabilità 0,68. Il test include solo grafi in cui X ha già un ruolo causale (65 su 120). Il calo della quota esterna dà AUC 0,781 [0,730; 0,839] e batte l'attività di +0,224: CONFERMATO. Spearman con la perdita vera 0,541. L'attribuzione osservata resta al caso (0,444). Senza i bracci con spinta esterna, negativi facili per costruzione, l'AUC è 0,685; dentro ogni braccio la correlazione è positiva (0,20–0,38).

**Formulazione.** In queste reti, la perdita di ruolo causale di un indicatore sotto pressione sulle sue cause non si vede dall'attribuzione dell'obiettivo all'indicatore. Si vede invece, in modo moderato, dal calo della quota esogena stimata delle attivazioni dell'indicatore. Il segnale sta nella provenienza delle attivazioni della causa, non nelle responsabilità sull'effetto.

---

## 8. Che cosa non è stato confermato

| Enunciato | Stato |
| --- | --- |
| T1: retroazione sulla dimensione produce code che scalano con il sistema | Non deciso (replica pulita, giro 11) |
| La sovradeterminazione $|\Omega|>1$ cresce per la dinamica | Non distinguibile dalla definizione (giri 18–19) |
| L'incollaggio di ricostruzioni locali diagnostica variabili nascoste | Falsificato (giro 15) |
| L'incollaggio rileva contesti con meccanismi diversi | Solo come controllo di sensibilità, segnale debole (giro 16) |
| Congettura W | Massimo alla criticità confermato con il disegno completo (giro 27), ma per l'esistenza delle cause, non per un calo dell'identificabilità, che resta 0,81–0,88; nella forma "pressione verso un indicatore = aumento di κ" non regge: l'attribuibilità all'indicatore cala senza arco (giri 22–23, 25); il calo viene dalla ridondanza creata scaldando le cause dell'indicatore (giro 24) |

---

## 9. Posizione rispetto alla letteratura esaminata

| Filone | Che cosa fa | Che cosa aggiunge questo lavoro |
| --- | --- | --- |
| Condizioni INUS (Mackie); causalità effettiva (Halpern–Pearl); sovradeterminazione (Lewis) | Definizioni di causa del singolo evento in modelli deterministici | Sufficienza probabilistica con tolleranza $\varepsilon$, misurata per intervento, in reti stocastiche; dipendenza esplicita dal regime $\sigma$; partizione $\mathcal{N},\mathcal{S},\mathcal{R}$ |
| Criticità nelle reti neurali (Shew, Plenz e colleghi) | Gamma dinamica, capacità e trasmissione d'informazione massime alla criticità, in forma aggregata | Enunciato sul singolo evento e scomposizione del massimo in composizione, saturazione e affidabilità (Proposizione 6) |
| Processi di Hawkes e rapporto di ramificazione (Filimonov e Sornette; Hardiman, Bercot e Bouchaud) | Stima dell'endogeneità media e della vicinanza alla criticità; cautela sui cambi di regime | Separazione tra esistenza e identificabilità della causa; limite di identificabilità (Proposizione 8); finestra di attribuzione (Congettura W) |
| Causalità attuale nei sistemi dinamici (Albantakis, Marshall, Hoel, Tononi, 2019) | Causa attuale = insieme minimale che massimizza un'informazione integrata (α), con marginalizzazione uniforme delle variabili esterne; vale anche per sistemi probabilistici; nella sovradeterminazione simmetrica la causa resta indeterminata; una sola transizione tra stati consecutivi, sistemi piccoli; l'osservazione da sola di norma non basta | Sufficienza con tolleranza sulla storia osservata, non informazione integrata; finestre di più passi; dipendenza dal regime; limite ontologico oltre la criticità; confronto quantitativo con un assegnatore osservazionale |
| Causal webs (Williams-Garcia, Beggs, Ortiz) | Cascate di eventi legati dalla struttura nota (o stimata con entropia di trasferimento) e dai ritardi; solo osservazione, nessun intervento; eventi spontanei come radici; nessuna scansione completa attraverso la criticità | Le c-web sono una genealogia di innesco: il giro 28 mostra che sotto ridondanza l'innesco diverge dalla necessità per intervento, quindi la genealogia osservata non identifica le cause necessarie |
| Fasci e causalità (CAN, HOLOGRAPH, Wu e colleghi) | Incollaggio di modelli causali locali | Nessun contributo positivo: tre piloti negativi o deboli |

La Proposizione 1 (Perron–Frobenius), il Lemma 2 (accoppiamento) e la Proposizione 7 (serie di Neumann) sono risultati standard applicati al caso; il Lemma 3 e le Proposizioni 4, 5 e 6 sono elementari. La novità non sta nella difficoltà delle dimostrazioni, ma nelle definizioni e nella loro combinazione:

- causa del singolo evento per intervento con tolleranza;
- scomposizione del picco;
- esistenza contro identificabilità.

Va verificata da un revisore esterno, in particolare contro la letteratura sulla causalità effettiva probabilistica e sull'attribuzione nei processi di Hawkes, che qui non è stata esaminata in modo sistematico.

---

## Fonti

- Esperimenti: bozza "Stillicidio causale — genesi delle reti di cogenza", giri 2–19, con pre-registrazioni, impronte e output conservati.
- W. L. Shew et al., *Neuronal avalanches imply maximum dynamic range in cortical networks at criticality*, J. Neurosci. 29 (2009). https://pmc.ncbi.nlm.nih.gov/articles/pmid/20007483
- W. L. Shew et al., *Information capacity and transmission are maximized in balanced cortical networks with neuronal avalanches*, J. Neurosci. (2011). https://pmc.ncbi.nlm.nih.gov/articles/PMC3082868
- V. Filimonov, D. Sornette, *Quantifying reflexivity in financial markets: towards a prediction of flash crashes*, Phys. Rev. E 85 (2012). https://arxiv.org/abs/1201.3572
- V. Filimonov, D. Sornette, *Apparent criticality and calibration issues in the Hawkes self-excited point process model*. https://ar5iv.arxiv.org/html/1308.6756
- S. J. Hardiman, N. Bercot, J.-P. Bouchaud, *Critical reflexivity in financial markets: a Hawkes process analysis* (2013). https://arxiv.org/abs/1302.1405
- D. Manheim, S. Garrabrant, *Categorizing Variants of Goodhart's Law* (2018). https://arxiv.org/abs/1803.04585
- L. Albantakis, W. Marshall, E. Hoel, G. Tononi, *What Caused What? A Quantitative Account of Actual Causation Using Dynamical Causal Networks*, Entropy 21 (2019). https://pmc.ncbi.nlm.nih.gov/articles/PMC7514949
- R. V. Williams-Garcia, J. M. Beggs, G. Ortiz, *Unveiling causal activity of complex networks*. https://arxiv.org/abs/1603.05659
- J. L. Mackie, *Causes and conditions*, American Philosophical Quarterly 2 (1965); D. Lewis, *Causation*, Journal of Philosophy 70 (1973); J. Y. Halpern, *Actual Causality*, MIT Press (2016): riferimenti classici, non riletti in questa fase.
