---
title: "/ai"
description: "Utilizzo delle AI in questo sito"
date: 2026-12-04
lastmod: 2026-12-09
slug: "ai"
image: "images/cover-ai.jpg"
comments: true
readingTime: true
toc: true
outputs:
  - html # override rispetto al default, in questo modo questa pagina non finisce nel feed rss
menu:
  main:
    identifier: "ai"
    parent: "slashes"
    weight: 10
    params:
      icon: "brain"
# draft: true
---

> Qui dichiaro come ho usato le AI in questo sito.  
> **Manifesto:** https://www.bydamo.la/p/ai-manifesto  
> **Directory:** https://slashai.page



# Schieramenti contrapposti
Sull'utilizzo delle AI per la creazione di contenuti, in alcune discussioni sembra che il web sia spaccato in due: da una parte gli **entusiasti** che pensano sia il superpotere che risolve qualunque problema, e dall'altra gli **oppositori** che appena annusano la possibilità anche remota che quanto hanno appena letto/visto sia stato creato anche con un minimo aiuto di una AI, subito lo schifano, lo insultano, e lo rifiutano integralmente.  

Esiste addirittura un protocollo ([human.json](https://codeberg.org/robida/human.json)) per dichiarare formalmente l'umanità dell'autore di contenuti, e per garantire quella di altri siti di cui ci si fida, creando un network virtuoso di fiducia. L'idea mi sembra interessante.



# La mia posizione
Sono piuttosto pragmatico, uso gli strumenti AI quando ritengo sensato farlo, e questa valutazione include il tipo di contenuto da generare, il suo significato per me, il costo, e il tempo risparmiato.



# Cosa ci faccio

## Testi: 100% hand-made  
Questo è un blog, quindi è principalmente testo.  
E uno dei motivi per cui esiste lo stesso blog è proprio quello di scriverci, di esprimere le mie idee con le mie parole.  
Quindi **tutto il testo che leggi qui è stato scritto rigorosamente da me**.

## Copertine: AI quando possibile  
Non ritengo le copertine degli articoli un contenuto importante in questo blog, e non sono mai state farina del mio sacco nemmeno prima delle AI.  
Per non rubacchiare immagini a caso online, preferisco generarle da zero incollando nel prompt l'intero post, dopo averlo scritto tutto o almeno abbozzato.  
Così ottengo una immagine nuova, e con un po' di elementi contestuali al testo, che deve restare il protagonista nel mio blog.

## Struttura/presentazione: AI usata intensivamente  
Per apportare modifiche ai file "sorgente" di questo blog (cioè override del tema, partials, CSS/SCSS, JS, font, icone, file di configurazione, e tutto il resto), che vengono compilati da Hugo per ottenere queste pagine, ho usato _pesantemente_ le AI.  
La cosa è iniziata come esperimento nel 2025 con risultati interessanti, ed è esplosa nel 2026 con risultati strabilianti, direi il 90% delle mie richieste soddisfatte alla prima iterazione, e probabilmente centinaia di ore di lavoro risparmiate per me.  
La mia conoscenza rudimentale di HTML e CSS, su cui in passato ho fatto molto editing manuale, ha reso i miei prompt abbastanza precisi e le mie aspettative molto aderenti al possibile risultato finale: questo sembra confermare che pilotare un LLM con un minimo di competenza di base sul tema possa offrire un grande beneficio senza perdersi in tentativi inutili e vicoli ciechi che necessitano di continui rollback.



# AI utilizzate
Mentre scrivo (fine 2026) non ho ancora acquistato un piano a pagamento: tutti i nomi che faccio di seguito quindi si riferiscono al rispettivo piano free.  
Spesso raggiungo il limite di utilizzo e sono costretto a fermarmi fino al successivo ripristino dei token free, ma non essendo questo un lavoro non ho alcun problema ad aspettare qualche giorno/settimana prima di proseguire; e durante questa attesa preparo i prompt che vorrò utilizzare in una nota di Google Keep.

**GitHub Copilot** integrato in VS Code: di gran lunga quello che ho usato di più per tutta la parte di **struttura**. E' uno strumento portentoso, e con un limite di utilizzo piuttosto generoso anche se si resetta solo a inizio mese, a differenza di altri LLM che hanno slot di utilizzo free molto più ridotti ma con reset dopo qualche ora.

**Gemini**: è quello che uso per la generazione di **immagini di copertina** (e in generale in tutte le cose quotidiane, al di là di questo sito).

**Claude**: usato brevemente prima di scoprire Copilot dentro a VS Code, per chiedergli come fare le modifiche e poi farmele a mano... è chiaro che avere l'agente Copilot che modifica direttamente i file del progetto aumenta l'efficacia di ordini di grandezza.

**Qwen2.5-Coder-7B**, modello **eseguito localmente** integrato in VS Code tramite estensioni "Continue" e "Cline" (in momenti diversi): ci ho fatto qualche prova ma non sono riuscito ad ottenere risposte utili. Credo si sia trattato di un problema di configurazione su cui non ho messo sufficiente attenzione, e ho lasciato perdere presto. Da rivedere senz'altro, l'uso di modelli locali va approfondito.



# Prompt che ho utilizzato
Quelli che seguono sono un piccolo sottoinsieme dei prompt che ho utilizzato, che rispondono a queste caratteristiche:
- sono successivi alla data di creazione di questa pagina, momento in cui ho scoperto che esiste [la slash page "/ai"](https://slashpages.net/#ai)
- mi sono ricordato di appuntarli qui dentro
- sono significativi, quindi un minimo articolati e diversi dagli altri già presenti qui



## 2026-12-04 Implementazione standard IndieWeb
_(prompt costruito da Gemini ed eseguito da Copilot in VSCode)_  

Sei un ingegnere web specializzato in Hugo e standard IndieWeb (Microformats2, Webmention, RelMeAuth, POSSE).
Analizza questo repository Hugo (inclusa la cartella `themes/` per rispettare la struttura e i blocchi/partial del tema attivo) e crea in locale i moduli necessari in `layouts/` senza rompere il layout o gli stili del tema.
Requisiti da implementare:
1. **Gerarchia Hugo**: Metti gli override in `layouts/` rispettando i percorsi del tema attivo. Se `baseof.html` o `single.html` del tema usano blocchi o partial specifici, integrali anziché sovrascriverli alla cieca.
2. **`layouts/partials/head.html` (o hook head del tema)**:
   - Aggiungi `<link rel="webmention" href="...">` e `<link rel="pingback" href="...">` basati su `.Site.Params.indieweb.domain`.
   - Genera `<link rel="me" href="...">` da `.Site.Params.indieweb.rel_me`.
   - Mantieni i feed alternativi RSS/Atom esistenti.
3. **`layouts/partials/h-card.html`**:
   - Crea un `h-card` riutilizzabile con `p-name`, `u-url`, `rel="me"`, `u-photo`, `p-note`, `p-locality`, `p-country-name` e lista link `rel="me"` letti da `.Site.Params.author` e `.Site.Params.indieweb.rel_me`.
4. **`layouts/_default/list.html` (e partial di lista se usato dal tema)**:
   - Avvolgi la lista in `h-feed` e ogni elemento in `h-entry` con `p-name`, `u-url`, `dt-published` (`2006-01-02T15:04:05-07:00`), `p-summary` / `e-content`, `p-category` e `p-author h-card`.
5. **`layouts/_default/single.html` (e partial articolo se usato dal tema)**:
   - Usa `<article class="h-entry">`, `<h1 class="p-name">`, `<time class="dt-published" datetime="...">`, eventuale `<time class="dt-updated" datetime="...">`, `<div class="e-content">` attorno a `{{ .Content }}`, `p-category` per i tag e una `h-card` annidata in `p-author h-card`.
   - Gestisci i campi Front Matter opzionali: `in_reply_to` (`u-in-reply-to`), `like_of` (`u-like-of`), `repost_of` (`u-repost-of`), `bookmark_of` (`u-bookmark-of`) e `syndication` (`u-syndication` con `rel="syndication"`).
6. **`layouts/partials/webmentions.html` e `layouts/partials/webmention-send-form.html`**:
   - `webmentions.html`: fetch lato client da `https://webmention.io/api/mentions.jf2` sul `.Permalink` corrente, raggruppando `like-of`, `repost-of` e `in-reply-to`/`mention-of` (`h-cite`).
   - `webmention-send-form.html`: form `POST` verso l'endpoint Webmention con `source` e `target` (`{{ .Permalink }}`).
7. **Configurazione**:
   - Mostra un blocco `hugo.toml` (o `config.toml`) di esempio con `[params.author]` e `[params.indieweb]` e indica chiaramente quali file hai creato o modificato.



## 2026-12-07 Modifiche alla homepage raffaelebianco.it
Riguardo ai link mostrati in questa pagina: 
- aggiungi le mie slashpages con l'icona più significativa (presa dalla stessa fonte delle altre icone presenti): /slashpages, /about, /now, /support, /uses.
- mostrali in almeno 2 colonne che abbiano lo stesso numero di elementi.
- su layout mobile orizzontale, impagina i link in 3 o 4 colonne: l'obiettivo è avere le icone più grandi per aumentare l'ergonomia.
- mostra per primi i link: blog, github, paypal, wishlist. Raggruppa i rimanenti link in queste categorie, visualizzando il raggruppamento a schermo e seguendo questo ordine:
  - slashpages: /slashpages, /about, /now, /support, /uses
  - media: yt, soundcloud, yt music
  - social: mastodon, bluesky, fb, ig, linkedin.



## 2026-12-08 Risorse in locale, layout responsive
- Per tutte le resources caricate da altri siti (es. fontawesome), scarica il file in locale e referenzia quello. Verifica che l'aspetto estetico del sito non sia cambiato alla fine di questo task, su tutti i layout responsive presenti.
- Quando Y viewport < 330 circa (trova tu il range corretto), parte del contenuto viene tagliato fuori dalla viewport.
- Quando viewport = 772x716 circa (trova tu i range corretti), vengono mostrate solo le icone dei link anche se c'è spazio per i testi.
- Quando Y viewport < 288 circa (trova tu il range corretto), i testi dei link spariscono e restano icone piccole e poco ergonomiche. 
Non va bene: fixa questi casi in modo che sia tutto ben leggibile e utilizzabile da mobile.



## 2026-12-08 Indentazioni, menu mobile, sottomenu
- Dimezza la indentazione degli elenchi puntati e numerati, a tutti i livelli di indentazione.
- Nella versione mobile:
   - il pulsante del main menu collassabile deve essere immobile in alto a destra nella viewport, nella stessa posizione di quando la pagina viene inizialmente caricata, e deve restare lì anche durante lo scrolling, in primo piano sopra al contenuto. Controlla questo posizionamento in modo che resti lo stesso se giro il dispositivo in orizzontale.
   - Se il post è privo di ToC, allora non mostrare il pulsante ToC quando faccio scroll verso l'alto.
   - Se clicco il pulsante ToC oppure quello per tornare in alto, allora chiudi il main menu
   - Quando visualizzi il mainmenu, voglio il blur applicato ai contenuti sottostanti
- Modifica questo progetto Hugo per aggiungere il supporto ai sottomenu (`parent` / `.Children`) nel menu principale (`site.Menus.main`) lavorando esclusivamente in override nella root del progetto, senza modificare alcun file dentro `themes/`.
Esegui questi passaggi:
1. Analizza la struttura attuale del tema in `themes/hugo-theme-stack/` (in particolare `layouts/partials/sidebar/left.html` e i relativi fogli di stile SCSS del menu) per replicare fedelmente markup, classi, icone Tabler (`params.icon`) e stato attivo (`.IsMenuCurrent` / `.HasMenuCurrent`).
2. Crea o aggiorna l'override `layouts/partials/sidebar/left.html` affinché ogni voce di `site.Menus.main`:
   - Continui a funzionare normalmente se non ha figli (`.HasChildren` falso).
   - Se ha figli (`.HasChildren` vero), renderizzi la voce padre e una lista annidata per `.Children` (supportando anche `params.icon` e `params.newTab` sulle voci figlie), mantenendo il sottomenu espanso automaticamente quando il padre o una delle voci figlie è la pagina attiva, oppure espandibile/richiudibile al click senza dipendenze esterne.
3. Aggiungi gli stili necessari in `assets/scss/custom.scss` (creandolo se non esiste) in modo che i sottomenu si integrino visivamente con la sidebar di Stack (rientro coerente, allineamento icone/testo, spaziatura, stato hover/active, dark mode e menu mobile).
4. Verifica che non ci siano errori di sintassi Go template o SCSS eseguendo `hugo --gc --minify` o controllando i file modificati, ed elenca brevemente i file creati/modificati e come testarli.



## 2026-12-09 Manifest PWA
Da mobile, lo smartphone mi propone "installa mywebsite": dove posso controllare le opzioni di questa funzionalità? ad esempio vorrei sostituire "mywebsite" con "Raffaele Bianco (homepage)".
