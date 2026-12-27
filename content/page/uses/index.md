---
title: "/uses"
description: "Gli strumenti che utilizzo"
date: 2026-12-27
lastmod: 2026-12-27
slug: "uses"
# aliases:
#   - 
image: "images/cover-uses.jpeg"
menu:
  main:
    identifier: "uses"
    parent: "slashes"
    weight: 60
    params:
      icon: "tools"
# draft: true
---

> [!WARNING] Pagina in aggiornamento

> Directory: https://uses.tech



# Questo sito

L'hosting è [il piano base "Topname" di Tophost](https://www.tophost.it/registrazione-dominio/), una azienda italiana dai prezzi imbattibili e con un discreto supporto clienti. Con il piano Topname ho esattamente quanto mi serve per un sito statico: nome a dominio, 1 GB di spazio, mailbox (che non uso), e supporto a HTTPS. Niente PHP, niente MySQL.  

L'intero sito (homepage [raffaelebianco.it](https://www.raffaelebianco.it) + blog) è statico: solo file, nessun database.  

La homepage è un file HTML che ho trovato in forma di template HTML5 gratuito ed ho editato pesantemente.  
Il javascript che produce l'[effetto Ken Burns](https://it.wikipedia.org/wiki/Effetto_Ken_Burns) nello sfondo lo ho trovato in un secondo tempo e lo ho aggiunto nel codice.  
Le icone sono quelle free di [Font Awesome](https://fontawesome.com/) e di [Tabler](https://tabler.io/icons).  
I font fanno parte della sterminata libreria di [Google Fonts](https://fonts.google.com).  
Il conteggio delle visite è gestito senza cookies tramite [Umami](https://umami.is).  
La homepage integra i [microformats](https://indieweb.org/microformats) per la compliance con l'[IndieWeb](https://indieweb.org/) e i tag per l'autenticazione [IndieAuth](https://indieweb.org/IndieAuth) tramite il mio dominio.  
La homepage consente l'installazione del sito su smartphone in forma di app [PWA](https://it.wikipedia.org/wiki/Progressive_Web_App) - feature che ho implementato più per gioco che per una reale utilità.  

Le pagine del blog sono invece generate e aggiornate attraverso il workflow che ora descrivo.  
Per la generazione del blog uso l'[SSG](https://en.wikipedia.org/wiki/Static_site_generator) [Hugo](https://gohugo.io/), installato sul PC per vedere l'anteprima in tempo reale aggiornata ogni volta che salvo qualunque file.  
Il tema Hugo è [Stack](https://stack.cai.im/), scelto dopo aver visionato tutti i temi su [themes.gohugo.io](https://themes.gohugo.io/) che hanno una demo online.  
Per l'editing della struttura e dei contenuti (e di qualunque altro file di testo) uso [VS Code](https://code.visualstudio.com/).  
Nella mia cartella Documenti ho creato la root locale del blog, in modo che sia inclusa automaticamente nei miei piani di backup e versionamento di [restic](https://restic.net) e di [Google Drive](https://drive.google.com/).  
Nella stessa root Hugo ho inizializzato un repo Git e l'ho collegato ad un nuovo repo su [GitHub](https://github.com/), ottenendo incidentalmente anche un terzo backup versionato online, ma soprattutto gli automatismi che ho impostato con le [GitHub Actions](https://docs.github.com/en/actions).  

Con VS Code creo e modifico i contenuti scritti in Markdown, intervengo sulla struttura e l'estetica con Copilot integrato, e termino con commit + push su GitHub.  
Una volta terminato il push, GitHub esegue automaticamente una Action che fa queste azioni in sequenza:  
1. Compila l'intero blog con l'[ultima versione di Hugo](https://github.com/gohugoio/hugo/releases), generando la cartella public/ che contiene i file da pubblicare.
1. Fa l'upload della cartella public nel mio spazio FTP su Tophost, nella cartella /blog/.
1. Se c'è almeno un nuovo blog post che ho scritto rispetto all'ultimo commit pushato, allora attua la [syndication](https://indieweb.org/Category:syndication) del post sui miei account [Mastodon](https://mastodon.uno/@raffaelebianco) e [Bluesky](https://bsky.app/profile/raffaelebianco.bsky.social), e se vanno a buon fine registra l'evento in un file TXT nel repo, così da non ripetere l'azione ai prossimi push.



# PKM
[Obsidian](https://obsidian.md/) per organizzare note e appunti, sia per uso personale (poco) che per lavoro (tanto).  
La mia installazione personale di Obsidian [raccoglie anche i miei highlights di KOReader]({{< ref "/post/2026/pimpmykindle#archiviazione-highlights-in-obsidian" >}}).



# Lettura
[Calibre](https://calibre-ebook.com/) per gestire la libreria di ebook sul PC.  

[Segnalibri magnetici](https://link.amazon/B0dbWnEZb) per i pochissimi libri di carta che ancora mi capita di leggere.  

Ebook reader:
* Fino a fine 2026: [Kindle Paperwhite 3 + jailbreak + KOReader]({{< ref "pimpmykindle.md" >}}).  
* Da fine 2026: [Onyx Boox Go 7 Color (Gen II)]({{< ref "ebook-reader.md" >}}).  



# Altro
➡️ [Software free che uso (anche) sul PC aziendale]({{< ref "software-free-uso-business.md" >}}).
