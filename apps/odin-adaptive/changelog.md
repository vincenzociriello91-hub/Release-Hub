# Odin Adaptive 0.2.0-alpha
- Primo collaudo attivo: nei giochi riconosciuti, dopo tre misure consecutive >=80 °C SoC o >=42 °C batteria, limite GPU 680→615 MHz se condizioni del kernel verificate.
- Rientro al limite originale dopo sei misure <=73 °C SoC e <=39 °C batteria o cambio attività; se altro controllore cambia il limite non viene sovrascritto.
- Nessuna modifica a CPU, governor, voltaggio, ventola o protezioni termiche. Cloud/navigazione/standby restano in osservazione.
- Nuovi report con frequenza GPU effettiva, limite GPU, limite CPU prime e stato dell'intervento. Collaudo fisico da confermare; per interrompere disabilitare il modulo e riavviare.
- Copia generica preserva l'associazione privata. Verifiche simulate, build e firma superate.
