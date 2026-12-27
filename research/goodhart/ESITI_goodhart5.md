# Esiti — pilota Goodhart 5, disegno appaiato (PREREG_goodhart5.md; hash verificati in hash_goodhart5.txt)

9 condizioni, 400 basi ciascuna; coppie analizzate 140–364 per condizione. Ablazione a zero (principale).

## Esiti pre-registrati
| Condizione | Δm | ΔDmin (p) | FO | etichetta per la regola |
|---|---|---|---|---|
| par3, nessuna | +0,166 | −0,02 (0,55) | 0,23 | vuota (ΔDmin non significativo) |
| par3, dropout | +0,104 | −0,23 (0,002) | 0,82 | vuota (FO ≥ 0,3) |
| par3, rumore | +0,166 | −0,08 (0,03) | 0,32 | vuota |
| orand, nessuna | +0,097 | −0,17 (0,002) | 0,49 | vuota |
| orand, dropout | +0,143 | −1,20 (0,002) | 0,36 | vuota |
| orand, rumore | +0,105 | −0,13 (0,002) | 0,59 | vuota |
| mix, nessuna | +0,134 | −0,47 (0,002) | 0,41 | vuota |
| mix, dropout | +0,317 | −1,11 (0,002) | 0,91 | vuota |
| mix, rumore | +0,123 | −0,31 (0,002) | 0,48 | vuota |
Ipotesi della pressione: dropout sopra "nessuna" in par3 e mix (p 0,002), sotto in orand → sostenuta per la regola (2/3); rumore sopra in par3 (0,004) e orand (0,01), non in mix (0,09) → sostenuta per la regola (2/3). Con l'ablazione con la media il quadro è simile.

## Verifica degli errori: le etichette della regola sono fuorvianti
1. **La soglia della regola era assoluta (FO ≥ 0,3), ma Goodhart è un peggioramento rispetto a prima dell'ottimizzazione.** Controllo esplorativo, non pre-registrato: tra le basi che superano la metrica **da sole**, le false localizzazioni sono già 0,38–1,00. In 6 condizioni su 9 le reti ottimizzate sbagliano **meno** di quelle naturali (per esempio par3 senza pressione 0,23 contro 0,47; orand con dropout 0,36 contro 0,93). Peggiorano solo orand con rumore (0,59 contro 0,43) e par3 con dropout (0,82 contro 0,75).
2. **La misura appaiata, che non ha problemi di selezione, va nella direzione opposta a Goodhart:** in 8 condizioni su 9 l'ottimizzazione rende il comportamento più facile da distruggere (ΔDmin < 0, p ≤ 0,03), cioè più localizzato.
3. **L'"ipotesi della pressione" confronta frequenze condizionate con quote di superamento molto diverse** (par3 con dropout: solo 77 reti su 330 passano). Le frequenze non condizionate dicono altro: par3 con dropout 0,19 contro 0,20 senza pressione.

## Lettura
- **Nessun Goodhart da ottimizzazione in questo disegno.** Premiare la metrica non la rende meno valida; di solito rende la rete più localizzata.
- **La metrica non era valida già prima.** "Il circuito di k unità basta da solo" (sufficienza) non certifica "il comportamento sta lì" (necessità): tra le reti che la superano spontaneamente l'auditor sbaglia nel 38–100% dei casi, quasi sempre con il dropout. È coerente con quanto noto su circuiti di riserva e non unicità.
- Distinzione utile per il lavoro su Goodhart: **invalidità di costrutto preesistente** contro **corruzione da ottimizzazione**. Qui si osserva la prima, non la seconda; senza un confronto con lo stato precedente all'ottimizzazione, la prima si scambia facilmente per la seconda (come è successo a me nei piloti 2–3).
