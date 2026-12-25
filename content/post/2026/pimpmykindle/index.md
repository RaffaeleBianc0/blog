---
title: "Pimp my Kindle"
description: "Elaborazioni di un ebook reader manco fosse un Ciao"
date: 2026-09-15
lastmod: 2026-11-13
categories: 
  - "tecnologia"
image: "images/cover.jpg"
draft: false
---

# TL;DR
Ho installato KOReader nel mio vecchio Kindle, ed è una bomba.  
Ti racconto come perché e come si installa, quali plugin sto usando, come gestisco libri e metadati anche sul PC.



# KOReader
Nel 2026 scopro per caso che sul [mio Kindle]({{< ref "kindle.md" >}}), ancora perfettamente funzionante, posso installare [KOReader](https://koreader.rocks).

KOReader è un software opensource per leggere ebook che si può installare in quasi tutti i dispositivi Kindle, Kobo, PocketBook e Android, e offre una tonnellata di possibilità in più rispetto al software originale Amazon.  
Le più interessanti per me sono:
- completo **distacco dall'ecosistema Amazon**: togliere cose dal cloud e conservarle dove decido io per tutto il tempo che desidero senza dipendere da scelte altrui, più passa il tempo e più mi sembra interessante
- supporto a plugin per **estendere ulteriormente le funzionalità**: si apre un mondo di possibilità che portano il Kindle ad un livello superiore
- **ricerca** di parole/frasi (evidenziando il testo oppure digitando) su dizionari multilingua scaricabili in locale, traduttori, Wikipedia online, e AI (tramite plugin - vedi più sotto)
- **connessione wifi al PC**, per gestire il filesystem del Kindle dal PC (con un qualunque client FTP come [FileZilla](https://filezilla-project.org) o [WinSCP](https://winscp.net), abilitando il server [SSH](https://it.wikipedia.org/wiki/Secure_Shell) integrato) e anche per connettere Calibre e gestire la libreria, sempre senza bisogno di cavi
- download di **feed RSS** per leggerli come "mini-libri" (es. le ultime notizie dai tuoi siti preferiti)
- accesso a **Dropbox** per leggere libri memorizzati su cloud (facoltà che poi non ho mai utilizzato perché gestisco tutta la libreria con Calibre - vedi più sotto)
- supporto alla **lettura di PDF** con reflow del testo, OCR, e raddrizzamento della scansione (interessante in teoria, ma di difficile attuazione su un dispositivo così poco potente)
- **controllo tipografico avanzato** (font, margini, kerning, orientamento dello schermo, e varie altre opzioni che il software Amazon non prevede)
- lettura di **formati ebook aggiuntivi** (anche se, con le possibilità di conversione offerte da Calibre, il formato dell'ebook diventa subito un non-problema)

Figurati se non mi vien voglia di provare!  
Ecco quello che ho fatto.  



# Jailbreak + installazione
Primo prerequisito per installare KOReader è aver fatto il _jailbreak_ del dispositivo.  
È una procedura facile e guidata passo dopo passo su https://kindlemodding.org.  

Nello stesso sito, la procedura termina con le indicazioni per installare KOReader, tramite un paio di comandi elementari da digitare direttamente sul Kindle.  



# Plugin
Ho ovviamente sperimentato un bel po' di plugin per KOReader, soprattutto per modificare l'interfaccia utente, ma anche per altre funzioni collaterali.  
Ti elenco quelli che sto usando ancora oggi, dopo opportuna scrematura - necessaria anche per evitare di appesantire troppo l'hardware molto limitato del mio ebook reader.

## Storefront
![](images/storefront.png)  
Appena installato KOReader, prima ancora di staccare il Kindle dal PC, la cosa da fare subito secondo me è installare [Storefront](https://github.com/ultimatejimmy/storefront.koplugin), perché consente di valutare, installare, aggiornare e rimuovere tutti gli altri plugin direttamente dal Kindle, senza doverlo collegare al PC.

## Bookshelf
![](images/bookshelf.webp)  
[Bookshelf](https://github.com/AndyHazz/bookshelf.koplugin) è la mia "home" preferita, anche dopo aver provato gli eccellenti [SimpleUI](https://github.com/doctorhetfield-cmd/simpleui.koplugin) e [ZenOS](https://github.com/xZenLabs/zen-os) per qualche giorno. Si può usare anche solo come sostituto della funzione "Libreria" di KOReader, e usare un altro plugin (come i 2 appena citati) per customizzare la home in modi diversi e più liberi, ma Bookshelf è già perfetta per le mie esigenze senza aggiungere altro e senza perdermi (ulteriormente) in un mare di possibilità extra.

## Bookends
![](images/bookends.webp)  
[Bookends](https://github.com/AndyHazz/bookends.koplugin) consente di personalizzare l'intestazione e il pié di pagina visualizzati durante la lettura, inserendo informazioni come tempo/pagine/percentuale di lettura trascorso/rimanente/totale rispetto al libro/capitolo/giorno/sessione di lettura corrente, progressbar di queste informazioni, autore del libro, titolo del libro e del capitolo corrente, eccetera eccetera.  
C'è una libreria di preset tra cui scegliere (dentro la quale trovi anche i miei, "rb" ed "rb2" al momento, poi se ne farò altri li aggiungerò), altrimenti puoi crearti il tuo preset direttamente sul dispositivo se sei anche tu uno smanettone.

## Shortcuts Toolbar
![](images/shortcutstoolbar.webp)  
[Shortcuts Toolbar](https://github.com/xusoo/shortcutstoolbar.koplugin) consente di aggiungere i comandi preferiti come iconcine direttamente nella toolbar di KOReader, invece di doverli scovare ogni volta nei suoi affollati menu.

## My Clippings
![](images/myclippings.webp)  
[My Clippings](https://github.com/nirajkamal/myclippings.koplugin) raccoglie tutti gli highlights che hai sottolineato in tutti i libri, e li mette in un unico ebook creato appositamente, così da poterli rivedere senza saltare da un libro all'altro. 

## Readest
L'[integrazione con Readest](https://github.com/readest/readest/wiki/Sync-with-Koreader-devices) è utile per caricare libri EPUB da KOReader al proprio account Readest e sincronizzarne l'avanzamento di lettura su più dispositivi, così da poter continuare la lettura su qualunque di essi mantenendo allineata la pagina dove si è arrivati.  
La [app Readest per Android](https://play.google.com/store/apps/details?id=com.bilingify.readest) mi permette di proseguire la lettura anche su telefono, mentre su PC basta accedere alla [webapp di Readest](https://web.readest.com/).  

In alternativa, rinunciando alla lettura su app Readest, la sincronizzazione tra più dispositivi KOReader si può fare con la funzione nativa, appoggiandosi al server KoSync europeo [`kosync.eu`](https://kosync.eu) (perché quello di default `koreader.rocks` è spesso irraggiungibile): puoi registrarti semplicemente con username e password a tua scelta direttamente da KOReader, usando lo stesso account su tutti i tuoi dispositivi.

## Hardcover
![](images/hardcover.png)  
[Hardcover](https://hardcover.app/join?referrer_id=169081) è una specie di "social per lettori", dove condividere quello che si sta leggendo e scoprire nuovi libri. Si può usare gratuitamente, oppure si può diventare Supporter per ottenere statistiche di lettura più avanzate.  
Il [plugin per Hardcover.app](https://github.com/Billiam/hardcoverapp.koplugin) consente la sincronizzazione automatica dei libri letti e del relativo progresso di lettura sul proprio account.

## KOAssistant
![](images/koassistant.png)  
[KOAssistant](https://github.com/zeeyado/koassistant.koplugin) consente di interagire con le AI partendo dal testo selezionato o dal libro.  
Per esempio puoi ottenere il riassunto del libro fino al punto dove sei arrivato, un recap sui personaggi, luoghi, eventi, argomenti finora incontrati nella lettura, traduzioni, riassunto di tutti gli highlights che hai creato nel libro, e tante altre cose... davvero potente.  
La configurazione non è immediata, ma seguendo le istruzioni nel repo GitHub non si sbaglia.  
Come provider per fare le prime prove suggerisco [OpenRouter](https://openrouter.ai/) che regala interazioni gratuite quotidiane senza dover pagare, e risultati discreti. Anche Google Gemini consente qualche prova, i risultati sono eccellenti, ma il credito free quotidiano mi pare si esaurisca molto presto, spesso con una singola interazione.  

## SleepRibbon
![](images/sleepribbon.png)  
[SleepRibbon](https://github.com/araponga321/sleepribbon.koplugin) consente di stampare informazioni sull'avanzamento della lettura in sovrimpressione sulla copertina del libro durante lo standby del dispositivo. Per i più meticolosi, è possibile personalizzare il ribbon su ciascun libro, per rispettare font colori impaginazione e "annegare" così il ribbon nella grafica originale.

## Reading Log
![](images/reading-log.webp)  
[Reading Log](https://github.com/stevenzamora1/reading-log) fornisce una pagina riepilogativa molto carina sulle tue statistiche di lettura.



# Fonts
[Nico Verbruggen](https://nicoverbruggen.be) ha costruito una raccolta di font aggiuntivi dedicati agli ebook reader.  
Puoi provarle in anteprima in [questo sito](https://ebook-fonts.nicoverbruggen.be), oppure scaricare direttamente i pacchetti dal [repository GitHub](https://github.com/nicoverbruggen/ebook-fonts/releases).

Per installare i font, basta copiare i file .ttf direttamente nella cartella /mnt/us/koreader/fonts.  
Per vederli in KOReader, basta riavviarlo (dal menu "hamburger" in alto a destra, "Exit > Restart KOReader").



# Finally free
Per concludere tutto come si deve, ho fatto queste ultime operazioni:

1. Ho **disassociato il Kindle dal mio account Amazon**, dal menu originale "Tutte le impostazioni > Il tuo account": la libreria è sparita (tanto gli stessi libri che ho acquistato nel tempo li ho già recuperati come file EPUB), e soprattutto sono sparite le maledette proposte commerciali di Amazon per l'acquisto di nuovi libri.  
Incidentalmente, la RAM occupata nel dispositivo durante la lettura è passata dal 70% circa al 55% circa, il che dovrebbe lasciare un po' più di "agilità" al sistema, che può servire per esempio per aprire file complessi.

1. Ho impostato l'**avvio automatico di KOReader** al riavvio del dispositivo (anche se riavviare un Kindle non serve quasi mai): prima ho installato il prerequisito [KUAL](https://kindlemodding.org/jailbreaking/Legacy/post-jailbreak/installing-kual-mrpi) e subito dopo la procedura [KOReader Autolaunch](https://github.com/meepcat55/Kindle-KOReader-On-Boot), sempre copiando i file dal PC tramite wifi.  

Nel rarissimo caso serva lanciare manualmente KOReader (ad esempio perché è crashato - raro, ma può capitare), basta cercare "koreader" nella barra "Cerca Kindle" standard e cliccare l'unico risultato ottenuto - giusto per risparmiarsi l'attesa dell'hard-reset completo, che ci mette 10 volte tanto (20 secondi di pressione continuata del tasto di accensione + altri 2 minuti di reboot + altri 15 secondi di avvio automatico di KOReader).



# Backup metadati in Calibre
La gestione ideale della propria biblioteca ebook locale si può fare usando [Calibre](https://calibre-ebook.com) su PC, questo valeva anche per il Kindle pre-jailbreak.  
Per Calibre segnalo [KOReader Calibre plugin](https://github.com/kyxap/koreader-calibre-plugin) che consente di importare i metadati di tutti i libri del dispositivo in Calibre: l'avanzamento della lettura, gli highlights, le note, i segnalibri, eccetera.  
E così sul PC ho sia l'intera libreria di EPUB che leggo sul Kindle, sia tutte le informazioni a corredo di quello che leggo, fatto automaticamente ogni volta che collego il Kindle a Calibre, e che rientra automaticamente nel mio piano di backup.  



# Archiviazione highlights in Obsidian
Infine, uno dei motivi interessanti per scegliere un ebook come supporto per la lettura secondo me è **archiviare i propri _highlights_**, cioè tutte le parti che ho sottolineato in tutti i libri, in modo da poter "ripassare" le parti significative quando voglio (e anche visualizzarne una random sempre diversa in Bookshelf/SimpleUI/ZenOS, così ripasso sempre qualche concetto utile).  
Per questa archiviazione mi piace usare [Obsidian](https://obsidian.md) sul PC, e per Obsidian esiste il [KOReader Highlights Importer Plugin for Obsidian](https://github.com/t5k6/obsidian-koreader-highlights) che estrae tutti gli highlights dal dispositivo e crea/aggiorna tutte le note nel vault in pochi istanti, popolandole anche con i metadati che descrivono il libro da cui gli highlights sono stati estratti.



# Conclusioni
Con quanto ho descritto qui sopra, ho **migliorato la mia esperienza di utilizzo del Kindle** aggiungendo possibilità e informazioni a contorno della lettura che mi sembrano interessanti, e che erano totalmente assenti nel software originale Amazon.  
In più, mi sono **sganciato dalle piattaforme online** che prima erano in possesso dei miei libri e dei miei metadati, così non vedo più suggerimenti commerciali e non rischio che vengano cancellati titoli che invece voglio conservare, anche qualora un domani decidessi di cancellare completamente il mio account Amazon.

Credo così di sfruttare al massimo questo vecchio Kindle fino a quando l'hardware reggerà - batteria e schermo in particolare.  
Quando sarà il momento di abbandonarlo, avrò tutta la mia configurazione KOReader + plugins + tutta la mia libreria + tutti i metadati già backuppati su PC, e sarà questione di poco traslocare tutto nel prossimo dispositivo.
