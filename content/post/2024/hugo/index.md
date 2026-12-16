---
title: "Hugo"
description: "No, non l'aperitivo altoatesino"
date: "2024-02-09"
lastmod: '2026-10-12'
categories: 
  - "tecnologia"
image: "images/hugo-logo.png"
---

In questo post ti racconto della ristrutturazione di questo blog per portarlo alla forma attuale.



# Cosa e quando

Fino al 2024 questo blog era hostato su [Wordpress.com](http://Wordpress.com), ne parlo nella [storia di questo sito]({{< ref "/post/2025/storia-del-sito#2015-blog-su-wordpress" >}}).

A inizio 2024 ho scoperto dell'esistenza degli [SSG _(Static Site Generators)_](https://en.wikipedia.org/wiki/Static_site_generator), software che trasformano contenuti scritti in [Markdown](https://en.wikipedia.org/wiki/Markdown) in siti web veloci e con le funzionalità che servono ad un blog.  
L'idea mi è sembrata intelligente, perché separa la flessibilità lato amministrativo (es. la configurazione di moduli, di un tema, l'uso di template e snippet/partials, l'uso di categorie e tag, eccetera) dal sito web pubblicato, un po' come fa chi scrive codice, lo compila, e pubblica solo l'applicazione ottenuta.
E io che pensavo che i siti statici fossero praticamente spariti!

Ci ho messo un po' di giorni a capire quale dei tanti SSG esistenti fosse quello su cui puntare, cioè quello aggiornato recentemente e regolarmente, e con una user-base la più estesa possibile per chiedere aiuto nel caso servisse.  

Ha vinto [Hugo](https://gohugo.io).

Lo ho scaricato (è un singolo eseguibile portable), ho subito provato a creare un micro-sito di prova in locale, ci ho messo meno di quanto pensassi e mi è piaciuto.



# Perché

Ho trasformato il mio blog da Wordpress a Hugo per questi motivi.



## Pubblicità

**L'economia dell'attenzione, la pubblicità ovunque e la profilazione costante sono il cancro che ha corrotto Internet**.  
Liberarmi di questo almeno nelle _mie_ pagine è stato il motivo numero 1 per la transizione a Hugo.

Questo è un piccolo blog, non mi serve chissà quale servizio per ospitarlo, basta il minimo, e il minimo quando si tratta di Wordpress significa Wordpress.com, che per offrire il suo servizio gratuito iniettava banner pubblicitari a casaccio in mezzo a quello che scrivo.



## Performance

Il motivo numero 2 sono le performance: **le pagine statiche generate da Hugo si caricano in un istante**, e va tutto veloce.  
Wordpress invece, che è un sistema super articolato per gestire siti dinamici, ad ogni click va ad interrogare un database e a costruire la pagina in tempo reale, e ci mette del tempo, lo senti quando fai click, e dopo tre click sei già nervosetto.  

I contenuti di questo blog li pubblico solo io e sono statici, cioè non cambiano fino alla prossima pubblicazione, quindi non mi serve un database sotto né potenza di elaborazione lato hosting per generare le pagine da zero ogni volta che il lettore clicca un link.  
Il 1996 è passato da un pezzo, oggi non è tollerabile dover *aspettare* il caricamento di semplici pagine web con dentro del testo e un paio di immagini.



## Sicurezza

Per risolvere il problema della pubblicità avrei potuto semplicemente installare Wordpress nel mio hosting.  
Ma non volevo cadere di nuovo nella [trappola sistemistica che ho già vissuto anni fa con i CMS]({{< ref "storia-del-sito.md#2005-cms" >}}): voglio solo pubblicare quello che scrivo, senza star dietro ai problemi di sicurezza di un database mysql, o dei plugin di Wordpress.

La scelta più sicura è sbarazzarsi di quelle dipendenze, e un sito statico mi sembra l'opzione più centrata per ottenere questo risultato.



## Markdown

Poi avevo voglia di editare i miei contenuti scrivendoli in Markdown dentro a [VS Code](https://code.visualstudio.com), ma potenzialmente anche con un qualunque editor di testo leggero da usare nel mio vetusto [IBM Thinkpad X60]({{< ref "pc-maggiorenne.md" >}}).

**Scrivere in Markdown usando un editor di testo**, invece che scrivere direttamente in un editor [WYSIWYG](https://it.wikipedia.org/wiki/WYSIWYG) come quello di Wordpress, è un'esperienza particolare.  
L'editor di testo, senza troppi pulsanti e menu, con la font a spaziatura fissa, senza automatismi, correzioni ortografiche, stili, e tutte le altre cose che fanno parte della stesura di testi al computer, è un po' come **la versione moderna della macchina da scrivere**: tiene l'occhio e la mente libera da distrazioni, e finisce che **scrivo con più gusto**.

Il Markdown lo stavo già usando da un bel po', sia per rendere un po' più strutturati i piccoli file di testo sparsi ovunque quando si lavora con i computer, sia soprattutto nell'uso quotidiano di [Obsidian](http://obsidian.md) che accompagna la mia vita lavorativa degli ultimi anni.



## Imparare

Come ultima motivazione ci metto la voglia di imparare i rudimenti di Hugo di per sé, come tecnologia e approccio diversi per pubblicare contenuti.



# Come

Per passare da Wordpress allo stato attuale del blog, ho fatto un po' di lavoro.



## Export e conversione

Prima di tutto ho **esportato tutto il contenuto da Wordpress su un file XML**, c'è il comando nella dashboard di amministrazione.

Poi ho usato [questo script](https://github.com/lonekorean/wordpress-export-to-markdown) per **convertire l'XML in una struttura di file Markdown compatibile con Hugo**.  
Lo script si è preoccupato anche di fare il download delle immagini dal mio blog Wordpress, posizionandole in modo ordinato e linkandole correttamente nei file Markdown generati.



## Tema 

Ho scelto un [tema per Hugo](https://themes.gohugo.io) che mi piaceva ([Stack](https://github.com/CaiJimmy/hugo-theme-stack)), perché ha una estetica ariosa che mi comunica semplicità, e una serie di caratteristiche e di funzionalità che cercavo:

* **colonne fisse ai lati** nella versione desktop (menu a sinistra, e widget a destra: quasi tutti i display dei PC sono 16:9, e tutto quello spazio ai lati del testo _deve_ essere utilizzato, dal mio punto di vista)
* **layout responsive**, che su schermi più piccoli toglie i widget e sposta il menu e ToC su pulsanti poco invasivi
* **categorie** personalizzabili (supporta anche i **tag**, ma non li uso per mantenere tutto più snello)
* **ToC** (Table of Contents) con evidenziatura dinamica del paragrafo visualizzato
* **ricerca** sui contenuti dell'intero blog

... ed alcune che non mi aspettavo ma che ho apprezzato:

* **gestione immagini** automatica (resize e carosello) 
* **light/dark mode** (a me piace dark, ma magari sotto all'ombrellone in spiaggia si legge meglio light)
* **feed RSS** automatico (qualcuno li usa ancora?)

Un po' di studio online e di esperimenti la sera, e a meno di qualche dettaglio questa nuova versione del sito era già pronta e navigabile in locale sul mio PC dopo poche ore.



## Deploy 

Per pubblicare il blog compilato con Hugo, inizialmente ho fatto il banale upload nel mio spazio FTP come facevo 30 anni fa, ma ho scoperto presto due approcci più raffinati.

Per primo [**Rclone**](http://rclone.org), un potente tool da linea di comando per sincronizzare file e cartelle con le destinazioni più diverse, tra cui anche un normale spazio FTP come nel mio caso.  

Dopo poco tempo però scopro il metodo che sto usando adesso, che aggiunge a tutto il workflow qualche feature che credevo di aver perso abbandonando Wordpress:

1. Modifico i miei file Markdown in locale usando VS Code, che è già il mio editor di testo preferito praticamente da quando è stato rilasciato nel 2015.  

1. Con l'integrazione [GitHub](https://github.com/RaffaeleBianc0) installata in VS Code, con un click faccio l'**upload dei file nuovi e modificati nel mio repository "blog" su GitHub**, che significa ottenere in automatico questi vantaggi:
    * **backup** online di tutti i file sorgente del blog
    * **versionamento** di ogni file (posso tornare indietro nella storia se qualcosa non mi piace o si rompe)
    * **editor VS Code online** per modificare i miei file da qualunque dispositivo e aggiornare così il blog anche quando non ho il mio PC: basta accedere al repo GitHub, premere il punto {{< tasto "." >}} sulla tastiera, e succede la magia! Si apre nel browser lo stesso ambiente VSCode che ho sul PC di casa, che punta direttamente alla stessa struttura di cartelle e che ha già le mie impostazioni abituali perché sono sincronizzate... è la perfezione! Poi quando torno al mio PC basta letteralmente 1 click nell'estensione GitHub di VSCode per fare il _pull_ di tutte le cose modificate online e allineare tutto.

1. [Questa](https://github.com/RaffaeleBianc0/blog/blob/main/.github/workflows/deploy.yml) [**GitHub Action**](https://github.com/features/actions) fa un'altra magia ogni volta che il mio repository "sente" una modifica, perché succedono automaticamente queste cose in background:
    * installa l'ultima versione di Hugo in una VM di GitHub
    * ricompila in quella VM il blog
    * dei file ottenuti, fa l'upload sul mio FTP solo di quelli aggiunti e modificati (questo modulo ogni tanto dà errore, ma amen, di solito al prossimo sync funziona)  

Sì, adoro quando i computer lavorano per me.



## Hack

Cercando il modo di avere la ToC anche nella versione mobile del blog (che di default era assente nel tema Stack fino ad una certa versione), ho poi trovato alcune informazioni per applicare sia quella che altre modifiche interessanti al tema, in questi blog:
- [MomentoDiMezzo.com](https://momentodimezzo.com/en/p/blog-customization)
- [LucasLifes.com](https://blog.lucaslifes.com/categories/hugo-blog/)

Mi sono anche fatto aiutare parecchio da **Copilot integrato in VS Code** per fare una tonnellata di modifiche strutturali che, senza una AI di supporto, non sarei mai stato capace di fare in tempi ragionevoli.  
Ecco l'elenco di quelle che ricordo di aver fatto, dalla più importante in giù:
* Implementazione dei Microformats2 per l'IndieWeb (RelMeAuth, Webmention, syndication, ...).
* Miglioramento della GitHub Action in modo che, oltre a compilare e pubblicare questo sito nel mio spazio FTP, generi anche i post per i nuovi contenuti sul mio account Mastodon tramite [Brid.gy](https://brid.gy).
* Aggiunta del pulsante "ToC" in basso a destra mentre scorri un post.
* Modifica comportamento widget "Archivi" nella pagina "Blog", in modo che su computer occupi tutto lo spazio verticale disponibile in modo responsive.
* Modifiche estetiche alla pagina "Archivi" (box quadrati, descrizione e metadati dell'articolo nelle card).
* Aggiunta di statistiche nella pagina "/about".
* Modifica all'ordine di caricamento dei componenti della pagina, in modo che il main menu venga caricato presto, e le immagini per ultime.
* Aggiunta delle syndication e delle Webmention in coda ai post, con stile aderente a quello della pagina.
* Tooltip su alcuni elementi dell'interfaccia, quando ci passi sopra col mouse.
* Generazione di nuovi shortcodes Hugo (es. per creare un pulsante partendo da una immagine, o per rappresentare un {{< tasto "tasto" >}} della tastiera).
* Popup di ricerca creato da zero, con stile aderente a quello della pagina.
* Generazione di nuove icone SVG per il main menu, semplicemente chiedendo "genera icone appropriate per ciascuna voce del menu".
* Modifiche minori sparse ovunque (font, dimensioni, bordi, colori, margini, davvero un po' di tutto).


Per inciso, vedere come l'AI studia la richiesta cercando documentazione online, interagisce con l'intero progetto Hugo applicando le modifiche nei file corretti, e le testa in autonomia aprendo un browser, tutto direttamente in VS Code, mi ha lasciato senza parole.  
E studiare la descrizione e il codice delle modifiche dopo che le ha fatte mi ha insegnato molto su come funziona Hugo.



# Godo

Insomma ho scavalcato i limiti di Wordpress e posso dire che **oggi le funzionalità e l'estetica di questo blog sono quelle che volevo**.  

Anche il viaggio per arrivare qui è stato molto stimolante, perché ho conosciuto e usato qualche strumento che prima avevo solo sentito nominare (Hugo, GitHub, Rclone, Copilot).
