# Release-Hub

## A cosa serve
È il deposito pubblico dei download: qui trovi le versioni pronte delle applicazioni e dei programmi, senza dover cercare nei repository di sviluppo.

## Come si usa
- Apri [Releases](https://github.com/vincenzociriello91-hub/Release-Hub/releases) e scegli il prodotto che ti interessa.
- Per ogni prodotto manteniamo la versione più recente e quella immediatamente precedente, utile se serve tornare indietro.
- Una nuova build viene pubblicata solo dopo i controlli previsti. La versione più vecchia viene rimossa soltanto quando il nuovo file, il download e il relativo manifest sono stati verificati.
- Non raccoglie rapporti, dati personali, credenziali, sorgenti interni o chiavi di firma.

## Diario
- 23–24 dicembre 2026: il deposito è diventato il punto di distribuzione comune. Sono stati pubblicati i primi candidati Android e predisposti i collegamenti per le applicazioni web.
- 24 dicembre 2026: adottata la regola di conservazione delle ultime due versioni per prodotto. Le compilazioni si fanno soltanto quando richieste.

- 24 dicembre 2026: ripristinati i due file cartografici pubblici di Cronache dei Varchi, con hash identici agli originali, in [Mappa offline Campania](https://github.com/vincenzociriello91-hub/Release-Hub/releases/tag/mappa-campania). È una risorsa dati separata, non una release APK. Nessuna nuova compilazione.

- 24 dicembre 2026: trasferiti gli strumenti pubblici [Odin telefono](https://github.com/vincenzociriello91-hub/Release-Hub/releases/tag/odin-telefono-tools-v1) e il pacchetto minimo [ClaudeCompagno 2.8.139](https://github.com/vincenzociriello91-hub/Release-Hub/releases/tag/claudecompagno-v2.8.139). Nessuna nuova installazione o esecuzione; il pacchetto è una verifica di migrazione, non un nuovo collaudo fisico.

## Regole tecniche
- Una release per prodotto e versione, tag `<app>-v<versionCode>` e nome asset esplicito; non usare un `latest` globale per tutte le applicazioni.
- Verificare package, versionCode, SHA-256, dimensioni e certificato di firma. Per i moduli Magisk, verificare ID, versione e hash.
- Prima di rimuovere una vecchia release, controllare che le due versioni più recenti dello stesso prodotto siano complete e che i manifest non puntino alla release rimossa. Le bozze e le prove non contano come versioni pubblicate. Non eliminare tag o release appartenenti ad altri prodotti.
- I file devono essere prodotti da sorgenti autorizzati, con firme gestite privatamente e senza esporre materiale riservato. La struttura della distribuzione non sostituisce le verifiche di sicurezza o di funzionamento dell'app.
