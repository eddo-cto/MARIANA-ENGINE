# PREREG golddoc1 — gold standard su documenti, verificabile in codice
40 note sintetiche costruite da dati pubblici World Bank (datasets/population, datasets/gdp, ODC-PDDL), economie con PIL 2000 >= 5 mld.
20 coerenti, 20 con UNA incongruenza interna (variazione 6, pro capite 5, tendenza 4, media 3, contraddizione 2).
Etichette ricontrollate da uno script indipendente che rilegge il testo: 40/40 (la v1 aveva 1 incongruenza annullata
dall'arrotondamento, N040: corretta escludendo le economie piccole prima di ogni corsa).
Limiti: testo a modello fisso (non documenti reali); la verità è la coerenza interna; gli auditor sono dello stesso modello.

Protocollo: auditor cieco, prompt fisso PROMPT_golddoc.md, 3 corse pilota. Porte = funzioni di Mariana:
prova strutturata 2E-c per i calcoli, grounding stretto per le citazioni. Una condanna è VALIDA se passa la porta e una
delle sue citazioni contiene il valore piantato. D1: quota di assoluzioni con difesa ancorata (citazione letterale).

Misure: Tipo I grezzo e dopo porta; potenza grezza, dopo porta, valida; ICC grezzo e dopo porta; instabili per tipo.
Ipotesi: (H1) la porta abbassa il Tipo I senza abbassare la potenza valida; (H2) ICC dopo porta >= ICC grezzo;
(H3) i casi senza calcolo (tendenza, contraddizione) sono i più instabili.
Dimensionamento: stessa regola di gold1 (ICC limite inferiore >= 0.8 -> niente corse extra, più elementi;
altrimenti m minimo per n_eff >= 59 sui coerenti e semiampiezza <= 0.10 sulla potenza). 100 corse solo se richieste dai calcoli.
