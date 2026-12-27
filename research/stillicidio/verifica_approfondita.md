# Stillicidio causale — verifica approfondita dello stato della teoria (25 dicembre 2026)

## 1. Che cosa è dimostrato
| Enunciato | Stato | Nota critica |
|---|---|---|
| A1 riduzione, A2 monotonia e controesempio, B1 limiti, C1 | dimostrati, elementari | strumenti |
| A3 risposta alla spinta a campana | dimostrato | è l'integrate-and-fire con sinapsi stocastiche: non distintivo |
| C2 l'ostruzione con ordini casuali rileva la sovradeterminazione | dimostrato, solo sotto monotonia | precedenti: Mackie (INUS), spiegazioni minimali multiple (MultEX) |

## 2. Che cosa è stato testato e come è andato
| Test | Modello | Esito |
|---|---|---|
| Cuore (salita) su dati reali | — | salita solo nel voto, già spiegata da modelli esistenti |
| Congettura O, repliche 1 e 2 | senza memoria, concrezione additiva | sostenuta (+0,012; +0,009) |
| Confronto diretto contro rinforzo uniforme | idem | sostenuto (+0,014, p < 0,002) |
| Pesi rimescolati (esplorativo) | idem | conta dove stanno i pesi (+0,019 [0,015; 0,024]) |
| Tipo di sovradeterminazione (esplorativo) | idem | ≈ 87% "di profondità" (cause a monte sufficienti), non canali paralleli |
| Conservazione senza memoria | senza memoria | +0,006, sotto soglia (p 0,058) |
| Memoria, conservazione η = 0,1 | con memoria | non rilevata, stima negativa |
| Memoria, conservazione η = 0,3 (ultimo tentativo) | con memoria | contraria per la regola; in realtà spostamento verso la saturazione, uguale con pesi rimescolati |
| Memoria, concrezione additiva (con o senza refrattarietà) | con memoria | non testabile: bistabile |
| Inversione delle classi (D-d) | azzeramento, refrattarietà | non rilevata (risoluzione 0,1) |
| Radicamento (E) | senza memoria | sostenuto, non distintivo |

## 3. Verifica degli errori (deep dive)
- **Statistica della sovradeterminazione nei modelli con memoria.** Contava i saturati come non sovradeterminati. Nei modelli senza memoria i saturati sono impossibili (con λ = 0 e nessun antenato forzato l'evento non avviene), quindi i test senza memoria non ne sono toccati. Nei test con memoria sì: l'ultimo tentativo va letto con la scomposizione.
- **Sentieri biforcati.** La forma "sovradeterminazione" della Congettura O è stata scelta dopo il primo giro. Le due repliche e il confronto diretto sono confermativi su grafi nuovi, ma l'ipotesi nasce dai dati.
- **Generalità.** Tutto su grafi casuali a grado d'ingresso fisso, k* = 2, H = 3. Né k* né H sono stati variati.
- **Precedenti (oracolo).**
  - La pluralità di reti minimali equivalenti è parente stretta della degenerazione: elementi strutturalmente diversi che svolgono la stessa funzione (Tononi, Sporns ed Edelman 1999, che ne danno misure informazionali; Edelman e Gally 2001).
  - La fuga verso la saturazione con rinforzo è un problema noto: la plasticità hebbiana da sola è instabile e porta ad attività in fuga, e richiede stabilizzazione omeostatica.
- **Indipendenza.** Tutti i giri di motore sono di livello 1: stesso modello autore e revisore.

## 4. Campionamento verbalizzato sulle ipotesi ancora aperte
| Ipotesi | prob. stimata | stato |
|---|---|---|
| L'effetto senza memoria cresce con H, perché cresce la sovradeterminazione di profondità | 0,30 | non testata |
| Con k* = 3 l'effetto cambia segno o sparisce | 0,20 | non testata |
| La letteratura sulla degenerazione contiene già "la plasticità d'uso aumenta la degenerazione" | 0,25 | da cercare |
| Su topologie reali (connettoma) l'effetto senza memoria non regge | 0,25 | non testata |
| Con un'omeostasi del tasso (non dei pesi) la memoria lascerebbe passare l'effetto | 0,15 | non testata |
| Errori di calibrazione nell'ultimo tentativo spiegano l'esito | 0,05 | esclusa: senza i grafi mal calibrati −0,018 |

## 5. Giudizio
La teoria oggi è un quadro di misura coerente (reti di cogenza, classi, ostruzione) con una sola previsione propria: nei sistemi senza accumulo nel tempo, il deposito sui canali usati aumenta la sovradeterminazione, soprattutto rendendo sufficienti le cause a monte. Nei sistemi con accumulo, che sono quelli che danno il nome alla teoria, la previsione non regge: la concrezione o destabilizza, o produce saturazione come qualsiasi dispersione dei pesi. Nessun dato reale osservazionale può oggi misurare la sovradeterminazione.
