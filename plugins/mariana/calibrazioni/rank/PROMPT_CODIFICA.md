Sei un codificatore di fonti. In FILE_FONTI trovi una lista di fonti (id, url, frase). Per ciascuna apri la pagina se serve
(WebFetch) e assegna un codice su quattro assi, usando SOLO queste definizioni. Non leggere altri file in /home/claude.

Asse A (chi parla e in che versione):
A1 emittente con autorità sul fatto, versione autentica (es. Gazzetta Ufficiale UE elettronica su EUR-Lex, bilancio
   depositato, sentenza sul sito della corte, comunicato dell'ente sui propri dati con il documento ufficiale).
A2 emittente con autorità, versione non autentica o non ufficiale (testo consolidato, sintesi, comunicato stampa dell'ente).
A3 terzo istituzionale con dovere di accuratezza (altra autorità pubblica, agenzia di rating, banca dati professionale).
A4 terzo generalista (stampa, blog, aggregatore, enciclopedia, sito di settore).
A5 soggetto interessato su sé stesso o fonte anonima.
A9 non determinabile.
Asse H (distanza dal fatto): H0 il dato è nel documento che lo produce; H1 la pagina riporta il documento che lo produce
   (lo cita o lo linka); H2 riporta un'altra fonte secondaria; H9 non si capisce da dove venga.
Asse V (validità temporale): Vok la pagina è la versione corrente o datata coerentemente con il fatto; V? non verificabile;
   Vx superata (aggiornata da versioni successive, rettificata).
(L'asse I, corroborazione, lo calcola il coordinatore: non assegnarlo.)
Scrivi SOLO FILE_USCITA come JSON [{"id":"...","A":"A1..A9","H":"H0..H9","V":"Vok|V?|Vx","motivo":"breve"}].
