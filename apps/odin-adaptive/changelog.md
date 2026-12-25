# Odin Adaptive 0.2.4-alpha (25 dicembre 2026)

- Protezione GPU reversibile: 615 MHz sui dispositivi/build verificati; interviene a 80 °C, dopo due campioni a 76 °C o a 75 °C con stato raffreddamento zero confermato. Ripristino dopo sei campioni ≤70 °C e batteria ≤39 °C oppure all'uscita dal gioco. Soglie sperimentali, protezioni originali intatte.
- Protezione aggiuntiva operativa anche con coda report piena. Sensori non validi non ripristinano un limite già applicato durante il gioco.
- 94 serie diagnostiche; due letture coerenti dello stato software ventola e tachimetro RPM solo se univoco. Stato software non prova rotazione. Nessuna scrittura alla ventola, CPU, RAM o tensioni.
- Associazione e coda preservate; compatibilità con report precedenti. Compilazione cloud, test e firma originale verificati. Collaudo fisico da effettuare a carico moderato.

# Odin Adaptive 0.2.3-alpha (25 dicembre 2026)

- 92 serie: 14 contatori passivi TCP e UDP4/UDP6 (ritrasmissioni, errori, buffer). Nessun traffico di test o informazione su indirizzi/pacchetti. Non equivalgono a ping, jitter o RTT del cloud.
- Raccolta più leggera: stesso snapshot Wi-Fi, letture termiche dirette senza riuso e meno processi. Da confrontare sul dispositivo con 0.2.2.
- Controllo GPU, RAM, CPU e ventola invariati; non cambia la rete. Associazione e coda preservate. Compilazione cloud e firma verificate, collaudo fisico da effettuare.
- Descrittore firmato della release disponibile per futuri aggiornatori verificati; il flusso Magisk attuale rimane a conferma dell'utente.

# Odin Adaptive 0.2.2-alpha (25 dicembre 2026)

- Protezione GPU temporanea 680→615 MHz più reattiva: un campione SoC ≥85 °C o due consecutivi ≥80 °C, batteria ≥42 °C, oppure ≤20% in scarica durante il gioco. Ripristino graduale o uscita dal gioco; soglie sperimentali, protezioni originali intatte.
- 78 serie diagnostiche limitate: stato batteria, capacità, cicli, rete e I/O, display/HDR/luminosità quando esposti, audio e controller come conteggi, motivo del limite GPU e durata della raccolta. I valori assenti restano non disponibili.
- Nessun overclock, nessuna modifica a CPU/RAM/ventola. Associazione privata e rapporti precedenti conservati. Test simulati e firma verificati; prova reale ancora necessaria. Non misuriamo ancora FPS, latenza di gioco o qualità dei singoli tasti/speaker.

# Odin Adaptive 0.2.1-alpha

- 52 serie di diagnostica automatica in sola lettura (RAM, CPU/GPU, disco, rete, batteria, termiche, display, endpoint audio e input, stato aggregato del sistema, SDK).
- Risolve i report standby con intervallo fino a 600 secondi; separa segmenti dopo sospensioni lunghe e mantiene la coda preesistente.
- Protezione GPU invariata; nessun intervento sulle impostazioni RAM. I test fisici di tasti e casse rimangono volontari; dati non esposti dal sistema restano sconosciuti.
- Aggiornare in Magisk e riavviare. Associazione privata conservata.

# Odin Adaptive 0.2.0-alpha
- Primo collaudo attivo: nei giochi riconosciuti, dopo tre misure consecutive >=80 °C SoC o >=42 °C batteria, limite GPU 680→615 MHz se condizioni del kernel verificate.
- Rientro al limite originale dopo sei misure <=73 °C SoC e <=39 °C batteria o cambio attività; se altro controllore cambia il limite non viene sovrascritto.
- Nessuna modifica a CPU, governor, voltaggio, ventola o protezioni termiche. Cloud/navigazione/standby restano in osservazione.
- Nuovi report con frequenza GPU effettiva, limite GPU, limite CPU prime e stato dell'intervento. Collaudo fisico da confermare; per interrompere disabilitare il modulo e riavviare.
- Copia generica preserva l'associazione privata. Verifiche simulate, build e firma superate.
