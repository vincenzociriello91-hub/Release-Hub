# Release-Hub

Deposito candidato per la distribuzione pubblica di nuove versioni delle applicazioni Android e dei moduli Magisk.

## Stato

Preparazione: nessun canale di aggiornamento di produzione è stato modificato. I precedenti percorsi di download restano validi fino al collaudo di compatibilità.

## Regole di distribuzione

- Una release per prodotto e versione, con tag univoco `<app>-v<versionCode>` e nome asset esplicito.
- Ogni APK deve riportare package, versionCode, SHA-256, dimensioni e impronta SHA-256 del certificato di firma Android originale verificato. Per i moduli Magisk: ID, versione, dimensioni e hash.
- I client selezionano solo il proprio prodotto e verificano l'identità dell'artefatto. Non si usa `releases/latest` globale per aggiornare un'app.
- I binari e i metadati vengono pubblicati solo dopo verifica di sicurezza, identità e compatibilità.
- Nessuna credenziale, chiave privata, rapporto diagnostico, dato personale o archivio storico privato viene pubblicato qui.
- Nessuna eliminazione dei depositi precedenti fino a collaudo e verifica di recuperabilità.
