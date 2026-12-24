---
title: "Software free che uso (anche) sul PC aziendale"
description: "... rispettando licenze d'uso e privilegi utente limitati"
date: 2026-08-20
lastmod: 2026-12-08
categories: 
  - "tecnologia"
image: "images/software.jpg"
# draft: true
---

A lavoro uso il notebook che mi è stato assegnato dall'azienda, e questo utilizzo è soggetto a policy che valgono per tutti i dipendenti.  
Questo mi ha portato a riflettere su un aspetto di cui non mi sono mai interessato granché: la **licenza d'uso dei software che scelgo di utilizzare** su questo PC.  
Per esempio ci sono alcuni programmi abbastanza noti nel panorama dei tool gratuiti, come PicPick e XnView, che usavo da anni anche su tutti i PC di lavoro che mi sono passati per le mani, senza aver mai verificato che la rispettiva licenza d'uso non lo consentiva. E molte aziende prevedono sanzioni disciplinari per l'installazione di software non autorizzato.

Il PC di lavoro inoltre spesso è **amministrato centralmente dal reparto IT**, e questo significa che installare software aggiuntivo è davvero scomodo, o addirittura impossibile, per me utente non-amministratore.

I due punti che ho appena descritto mi hanno portato a cercare e trovare alcune soluzioni di cui voglio parlare in questo articolo:
- scoop
- software free utilizzabili anche a lavoro



# scoop
Questo tool da riga di comando (CLI) serve a installare software nel profilo utente invece che a livello di sistema, quindi non servono i privilegi amministrativi.  
Sorpresa: il fatto che sia un tool CLI rende le installazioni molto più **facili** di quanto lo siano normalmente con Windows, avvicinandole alla praticità e immediatezza offerte dai package manager in Linux.

A grandi linee, l'installazione tradizionale di un programma prevede di recuperare il setup, eseguirlo con un utente che abbia diritti amministrativi, e ottenere la scrittura di file in `C:\Programmi` e di alcune chiavi di registro.  
L'installazione dello stesso programma tramite scoop invece ne scarica una versione "portable", la estrae in `%USERPROFILE%\scoop\<nomeapp>`, e aggiunge al menu Start dell'utente l'icona necessaria ad avviarlo.  
Per me utente finale non cambia quasi nulla, tutto funziona come se l'app fosse stata installata col metodo tradizionale, ma con alcuni vantaggi interessanti, tra cui forse quello che preferisco è l'aggiornamento massivo di tutte le applicazioni installate tramite scoop con un singolo comando elementare: `scoop update *` e fa tutto da solo.  
La libreria di app supportate è davvero gigantesca, e ci sono molto probabilmente tutti i programmi che usi quotidianamente.  

Incidentalmente, da quando uso scoop ho scoperto anche un bel po' di tool da console davvero ben fatti (fzf, ov, btop++, gping, powerping, bat, zoxide, ...), che spingono ad usare di più il tastiera e terminale invece di mouse e finestre, con i tipici vantaggi di efficienza che questa scelta comporta.



# Applicazioni free
Di seguito faccio un rapido cenno alle app free anche per uso business alle quali non voglio più rinunciare.



## 7-Zip
**Sostituisce:** WinZip, WinRAR, Cartelle compresse di Windows  
**Website:** https://www.7-zip.org  
**scoop:** `scoop install 7zip`

Programma essenziale nella sua estetica ancorata ai primi anni 2000, e perciò veloce ed efficace.  
Il supporto al formato .7z è stato aggiunto in Win11, ma la praticità dell'originale 7-Zip per creare ed estrarre archivi tutto da menu contestuale di Explorer resta finora imbattuta.



## VSCode
**Sostituisce:** Blocco note, Notepad++  
**Website:** https://code.visualstudio.com/  
**scoop:** `scoop install vscode`

Questo è l'editor di testo che preferisco, fin da quando è uscito.  
È un po' pesante, ma le funzioni che offre compensano ampiamente il mezzo secondo in più che ci mette ad avviarsi (il che accade una volta alla settimana, perché ce l'ho costantemente aperto).  
Vedo molti colleghi affezionati a [Notepad++](https://notepad-plus-plus.org/), programma eccellente che usavo prima di VSCode, e che a volte mi torna ancora utile per aprire file giganteschi (es. alcuni log "maturati" per mesi); ma la comodità e la potenza di VSCode per l'uso quotidiano sono secondo me superiori.  
Se poi consideriamo l'integrazione con GitHub Copilot e la quantità di crediti free utilizzabili ogni mese per sviluppare qualunque idea in qualunque linguaggio di programmazione e di markup... il paragone perde di significato, e VSCode diventa uno degli strumenti migliori per fare davvero di tutto.

Queste sono le estensioni principali che mi sono utilissime nel lavoro che faccio (le trovi tutte con la ricerca integrata nel pannello delle estensioni di VSCode, <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>X</kbd>):

1. **Rainbow CSV**: fondamentale per lavorare con i CSV, perché colora le colonne, consente di visualizzarle allineate verticalmente, consente di verificare la struttura del CSV e di interrogarlo con delle query in simil-SQL.

1. **Bookmarks**: una scorciatoia da tastiera per mettere/togliere un segnalibro nella riga corrente, un'altra scorciatoia per andare al prossimo segnalibro. Essenziale, in tutti i sensi.

1. **TODO Highlight**: evidenzia e raccoglie tutti i TODO e i FIXME inseriti nei file di testo di un intero progetto (tipicamente codice sorgente), così da ritrovarli con un click.

1. **XML Tools**: formatta correttamente file XML, e consente di navigare l'XML tramite un tree

1. **Output Colorizer**: colorazione della sintassi per i file LOG (molto usati dal prodotto di cui mi occupo)

1. **syslog-ng**: colorazione della sintassi per i file .syslog (molto usati dal prodotto di cui mi occupo)

1. **FlexLM**: colorazione della sintassi per i file di licenza FlexLM (usati dal prodotto di cui mi occupo)

1. **REG**: colorazione della sintassi per i file REG (Windows Registry)




## ShareX
**Sostituisce:** Strumento di cattura, PicPick  
**Website:** https://getsharex.com  
**scoop:** `scoop install sharex`

Salvare uno screenshot fa parte delle funzioni del sistema operativo: in Win11, <kbd>Win</kbd>+<kbd>Shift</kbd>+<kbd>S</kbd> avvia la app "Strumento di cattura", che va bene per le esigenze di base, anche per registrare brevi video.

Però appena ti serve fare "meglio" queste cose, ti accorgi che allo Strumento di cattura mancano tante funzionalità.  
Per anni ho risolto usando PicPick in versione free, che non è niente male, ma recentemente ho verificato che la sua licenza d'uso non ne consente l'uso free per scopi business, e io a lavoro faccio davvero un sacco di screenshot.

Qualche ricerca, qualche prova veloce, ed ecco la mia soluzione: **ShareX**.  
Highlights:
- evidenzia i bordi delle finestre al passaggio del mouse, così catturi la finestra intera con un click singolo, oppure fai il classico drag'n'drop per fare il riquadro grande quanto vuoi
- puoi disegnare frecce vettoriali e curvarle (Bézier)
- puoi applicare timbri progressivi 1 2 3 4 che puntano dove vuoi con una freccia, eccellente per dare istruzioni su quali click fare in sequenza
- puoi registrare video, sia mp4 con audio, sia gif animate, ottime per documentare brevi passaggi

Poi ci sono una quantità di altre funzioni che non sto usando, tra effetti, automatismi, e procedure varie: OCR, caricamento automatico online, eccetera.  

Tutto questo ben di dio non intralcia l'uso "snello" che era un punto forte di PicPick, perché sono tutti comandi disponibili nell'iconcina nella tray che vai a cercare solo se ti servono, ma per l'uso quotidiano ti basta un click sulla stessa iconcina o un colpo di STAMP sulla tastiera, e fai il tuo screenshot.



## nomacs
**Sostituisce:** app "Foto" e "Microsoft Designer" di Windows, XnView, IrfanView  
**Website:** https://nomacs.org  
**scoop:** `scoop install nomacs`

Velocissimo visualizzatore di immagini.  
Già questo basta a farmelo preferire alla app di default "Foto" distribuita con Windows, che è lenta in modo imbarazzante.  
Stesso discorso per le possibilità di modifica delle immagini, nettamente superiori a quelle del default "Microsoft Designer" sempre distribuito con Win11.



## restic
**Sostituisce:** qualsiasi software/metodo di backup  
**Website:** https://restic.net  
**scoop:** `scoop install restic`

Tool opensource a linea di comando che ha tutte le caratteristiche necessarie a supportare un buon piano di backup:  
* **versioning**, perché se ti becchi un ransomware e il nuovo backup sovrascrive quello precedente hai perso tutto
* **cifratura**, perché se ti rubano il backup almeno non riescono ad accedere ai dati
* **deduplicazione**, per occupare meno spazio sul supporto
* **performance**, è davvero velocissimo ad analizzare interi dischi e backuppare solo le cose cambiate
* **local+cloud**, può scrivere il backup su molte destinazioni
* è **scriptabile** (ovviamente, essendo CLI), così posso controllarne l'esecuzione in modo preciso (es. percorsi, schedulazione, log, report a schermo)
