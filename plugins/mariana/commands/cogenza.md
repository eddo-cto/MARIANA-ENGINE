---
description: Reti di cogenza di un evento (cause sufficienti minime), sovradeterminazione, classe N/R/S, ostruzione tra contesti.
argument-hint: <descrizione dell'evento, degli antecedenti candidati e dell'oracolo di sufficienza>
---
# /cogenza — reti di cogenza (stillicidio causale)

Usa `mariana/cogenza.py` per un evento di cui si possono **rigiocare** gli antecedenti (simulazioni, pipeline
software, sistemi deterministici). Con soli dati osservazionali la misura non è applicabile: dillo e fermati.

## Procedura
1. Definisci l'insieme C degli antecedenti candidati (|C| ≤ 16 per l'enumerazione esatta) e l'oracolo
   `sufficient(S)`: forzando solo S e togliendo gli altri, l'evento si produce ancora? Se la casualità va rigenerata,
   fornisci anche `prob_sufficient(S)`.
2. Verifica: l'oracolo congela esiti casuali? Allora misura raggiungibilità su un campione, non un intervento pieno:
   dichiaralo. La minimalità tra livelli diversi gonfia la sovradeterminazione "di profondità": se possibile passa
   `depth_of`.
3. Esegui `analyze`, ed eventualmente `random_order_estimate` (con molti ordini) e `obstruction`.
4. Riporta le reti, la sovradeterminazione, la classe e i limiti. Non trarre previsioni sostanziali: in simulazione
   quelle della teoria non hanno retto nei sistemi con memoria (docs/STILLICIDIO.md).
