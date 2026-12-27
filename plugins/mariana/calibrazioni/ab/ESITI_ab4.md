# ESITI ab4 — difesa a valle da ruolo separato (Haiku)
Difetti trovati per corsa dopo la difesa (D) contro il braccio con porta di difesa negli auditor (G):
realdoc4 (18): D 9,7,7,8,9,8,5,7 (media 7,50); G media 6,25; N senza difesa 7,88.
realdoc3 (21): D3 10,11,10,7,10,9,8,8 (media 9,13); G3 media 9,38; N3 senza difesa 11,12.
H5 (D − G >= 1, p < 0,05): +1,25, p = 0,035. Raggiunta.
H5r (D3 − G3 > 0, p < 0,05): −0,25, p = 0,71. NON raggiunta: la replica fallisce.
H6 (falsi D − G <= 0,25 a corsa): 0,25. Raggiunta al limite.
Descrittivo: la difesa ha tolto in media 0,38 difetti veri su realdoc4 e 2,0 su realdoc3; falsi allarmi tolti: 1 su 3 (realdoc4)
e 1 su 1 (realdoc3). Una sola "cade" senza citazione letterale.
Diagnosi (descrittiva): sui difetti veri persi in realdoc3 il difensore ha citato (a) la nota generica "may not add up due to
rounding" contro scarti di 3 e 9 miliardi, oltre l'arrotondamento; (b) in più casi il passo stesso che contiene il difetto
inserito ("It includes the Borrower's official public holidays", la frase con 6.620, il "However" della clausola contraddittoria).
ESPLORATIVO, NON pre-registrato (regole formulate dopo aver visto i dati): (a) una difesa non può citare il passo accusato;
(b) una difesa contro un rilievo di calcolo vale solo se il nucleo (verifica_strutturata) dice che lo scarto sta nell'arrotondamento.
Con le due regole: realdoc4 media 7,75, realdoc3 10,75 (falsi 0,25 e 0,125 a corsa). Va confermato su una batteria nuova.
Lettura: un difensore LLM a valle, con la sola condizione della citazione letterale, toglie più difetti veri che falsi allarmi.
I falsi allarmi sono già rari (sotto 0,4 a corsa); il guadagno vero è togliere la porta dagli auditor. Le due regole
deterministiche rendono la difesa quasi innocua, ma non ne dimostrano ancora l'utilità.
