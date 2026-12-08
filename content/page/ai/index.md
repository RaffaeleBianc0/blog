---
title: "/ai"
description: "Utilizzo delle AI in questo blog"
date: 2026-12-04
lastmod: 2026-12-08
slug: "ai"
# image: "cover.jpeg"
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

> WIP: pagina in costruzione



# Due schieramenti
WIP pro/contro uso AI



# Cosa ci faccio
WIP no testi, sì copertine, sì struttura



# AI utilizzate
WIP piani free, nomi



# Prompt che ho utilizzato

Quelli che seguono sono un piccolo sottoinsieme dei prompt che ho utilizzato, che rispondono a queste caratteristiche:
- sono successivi alla data di creazione di questa pagina, momento in cui ho scoperto che esiste [la slashpage "/ai"](https://slashpages.net/#ai)
- mi sono ricordato di appuntarli qui dentro
- sono significativi, quindi un minimo articolati e diversi dagli altri già presenti qui



## 2026-12-04 Implementazione degli standard IndieWeb (prompt costruito da Gemini ed eseguito da Copilot in VSCode)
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



## 2026-12-07 Modifiche estetiche alla homepage raffaelebianco.it
Riguardo ai link mostrati in questa pagina: 
- aggiungi le mie slashpages con l'icona più significativa (presa dalla stessa fonte delle altre icone presenti): /slashpages, /about, /now, /support, /uses.
- mostrali in almeno 2 colonne che abbiano lo stesso numero di elementi.
- su layout mobile orizzontale, impagina i link in 3 o 4 colonne: l'obiettivo è avere le icone più grandi per aumentare l'ergonomia.
- mostra per primi i link: blog, github, paypal, wishlist. Raggruppa i rimanenti link in queste categorie, visualizzando il raggruppamento a schermo e seguendo questo ordine:
  - slashpages: /slashpages, /about, /now, /support, /uses
  - media: yt, soundcloud, yt music
  - social: mastodon, bluesky, fb, ig, linkedin.



## 2026-12-08 Risorse in locale, bugfix sul layout responsive
- Per tutte le resources caricate da altri siti (es. fontawesome), scarica il file in locale e referenzia quello. Verifica che l'aspetto estetico del sito non sia cambiato alla fine di questo task, su tutti i layout responsive presenti.
- Quando Y viewport < 330 circa (trova tu il range corretto), parte del contenuto viene tagliato fuori dalla viewport.
- Quando viewport = 772x716 circa (trova tu i range corretti), vengono mostrate solo le icone dei link anche se c'è spazio per i testi.
- Quando Y viewport < 288 circa (trova tu il range corretto), i testi dei link spariscono e restano icone piccole e poco ergonomiche. 
Non va bene: fixa questi casi in modo che sia tutto ben leggibile e utilizzabile da mobile.



## 2026-12-08 Indentazioni, pulsante menu mobile, supporto ai sottomenu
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
