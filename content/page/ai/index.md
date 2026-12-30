---
title: "/ai"
description: "Utilizzo delle AI in questo sito"
date: 2026-12-04
lastmod: 2026-12-30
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

> **Manifesto:** https://www.bydamo.la/p/ai-manifesto  
> **Directory:** https://slashai.page



# Schieramenti
Sull'utilizzo delle AI per la creazione di contenuti, in alcune discussioni sembra che il web sia spaccato in due: da una parte gli **entusiasti** che pensano sia il superpotere che risolve qualunque problema, e dall'altra gli **oppositori** che appena annusano la possibilità che quanto hanno appena letto/visto sia stato creato anche con un minimo aiuto di una AI, subito lo schifano, lo insultano, e lo rifiutano integralmente.  

Esiste addirittura un protocollo ([human.json](https://codeberg.org/robida/human.json)) per dichiarare formalmente l'umanità dell'autore di contenuti, e per garantire quella di altri siti di cui ci si fida, creando un network virtuoso di fiducia. L'idea mi sembra interessante.

Per quanto mi riguarda, cerco come sempre di essere molto pragmatico: il luddismo è poetico ma poco praticabile, mentre l'efficacia degli strumenti AI (opportunamente governati) è oggettivamente strabiliante, quindi li uso in base a quello che devo farci - una valutazione che considera il tipo di contenuto da generare, il suo significato/importanza, e il tempo risparmiato.



# Cosa ci faccio

## Preparazione: 50% AI

Per **documentarmi** su quello di cui voglio scrivere, spesso faccio la prima sgrezzatura con l'AI, e poi un secondo round di approfondimento con una normale ricerca su quanto ho ottenuto dalla AI, sia per scongiurare allucinazioni, sia per trovare informazioni alla fonte, invece che rimasticate da un software.  

La **struttura dei post** è quasi sempre costruita a mano; solo in pochi casi ho chiesto una idea ad una AI sulle sezioni da sviluppare, per avere una base di partenza immediata e iniziare a scrivere immediatamente.  
Faccio molto spesso modifiche a questa struttura iniziale man mano che lavoro su un post, capita anche dopo averlo pubblicato: aggiungo capitoli, li raggruppo sotto ad un nuovo capitolo "padre", eccetera, ogni post è un organismo vivente in evoluzione.



## Testi: 0% AI

Uno dei motivi principali per cui ho fatto questo blog è la scrittura stessa, come canale per esprimermi e per lasciare qualcosa di me.  
Quindi **tutto il testo che leggi qui è stato scritto rigorosamente da me**, _100% hand-made_, e non ci sono copia-e-incolla di paragrafi generati da AI "tanto per fare volume".  



## Check finale: 50% AI

Quando ho concluso un testo, spesso copio-e-incollo tutto dentro una AI, e termino il prompt chiedendo: "è tutto corretto?".  
Se dalla risposta emerge qualcosa su cui lavorare, allora procedo seguendo sempre lo stesso iter della fase "Preparazione" di cui scrivevo sopra perché voglio sempre convergere verso un contenuto che sia mio, ma privo di errori, che il web è già farcito di disinformazione e non voglio contribuire a rovinarlo ulteriormente.



## Copertine: 75% AI

In questo blog, fatto soprattutto di testo, le copertine degli articoli sono solo una decorazione.  
E non sono mai state farina del mio sacco nemmeno prima delle AI, quando andavo a rubacchiare immagini online.  

Oggi preferisco generarle da zero incollando nel prompt l'intero post, dopo averlo scritto tutto o almeno abbozzato.  
Quando vedo le immagini AI-generated in generale mi sembrano un po' tutte uguali, spesso le riconosci a prima vista, e non è che mi piaccia questa cosa; ma come sfondo sotto al titolo generato in 30 secondi, mi va benissimo ottenere una immagine pertinente e che regali un po' di colore alla pagina.  

L'unica eccezione all'AI sono alcune copertine di script o webapp che ho realizzato, e che mi piace catturare in GIF animate con [ShareX]({{< ref "software-free-uso-business#sharex" >}}), così ottengo una copertina animata che dà un po' di movimento al blog.


## Struttura/presentazione: 90% AI

Per apportare modifiche ai file "sorgente" di questo blog (cioè override del tema, partials, shortcodes, CSS/SCSS, JS, font, icone, file di configurazione, e tutto il resto), che vengono compilati da Hugo per ottenere queste pagine, ho usato _pesantemente_ le AI.  

La cosa è iniziata come esperimento nel 2025 con risultati interessanti, ed è esplosa nel 2026 con risultati strabilianti, direi il 90% delle mie richieste soddisfatte alla prima iterazione, e letteralmente _decine di ore_ di lavoro risparmiate per me.  

La mia conoscenza rudimentale di HTML/CSS/JS, su cui in passato ho fatto molto editing manuale, ha reso i miei prompt abbastanza precisi e le mie aspettative molto aderenti al possibile risultato finale: questo sembra confermare che pilotare un LLM con un minimo di competenza di base sul tema possa offrire un grande beneficio senza perdersi in tentativi inutili e vicoli ciechi che necessitano di continui rollback.



# AI utilizzate

Mentre scrivo (fine 2026) non ho ancora acquistato un piano a pagamento: tutti i nomi che faccio di seguito quindi si riferiscono al rispettivo piano free.  

Spesso raggiungo il limite di utilizzo e sono costretto a fermarmi fino al successivo ripristino dei token free, ma non avendo scadenze da rispettare non ho alcun problema ad aspettare qualche giorno/settimana prima di proseguire; e durante questa attesa preparo e affino i prossimi prompt in una nota di Google Keep.

**GitHub Copilot** integrato in VS Code: di gran lunga lo strumento AI che ho usato di più per tutta la parte di **struttura**, perché ad ogni richiesta analizza la cartella sorgente Hugo, interviene autonomamente su più file, e quando serve si fa da solo i test aprendo un browser dentro a VS Code e simulando vari layout e i click dell'utente... portentoso!  
Ha pure un limite di utilizzo piuttosto generoso e con reset a inizio mese, a differenza di altri LLM che hanno slot di utilizzo free molto più ridotti ma con reset dopo qualche ora.

**Gemini**: è quello che uso per la generazione di **immagini di copertina**, e anche per **generare i prompt da usare dentro a Copilot** (e in generale in tutte le cose quotidiane, al di là di questo sito).

**Claude**: usato brevemente prima di scoprire Copilot in VS Code, per chiedergli come fare le modifiche e poi farmele a mano... è chiaro che avere l'agente Copilot che modifica direttamente i file del progetto e si fa da solo i test aumenta l'efficacia di ordini di grandezza, quindi per ora Claude è parcheggiato.

**Qwen2.5-Coder-7B**, modello **eseguito localmente** integrato in VS Code tramite le estensioni "Continue" e "Cline": ci ho fatto qualche esperimento ma non sono riuscito ad ottenere risposte utili.  
Credo si sia trattato di un problema di configurazione su cui non ho messo sufficiente attenzione, e ho lasciato perdere presto; oppure può essere che modelli così piccoli non riescano a gestire la complessità dei prompt che sottoponevo.  
Comunque è un tema su cui voglio tornare senz'altro, l'uso di modelli locali va approfondito, magari per i task più semplici visto che non dispongo di una GPU granché potente.



# Prompt che ho utilizzato
Quelli che seguono sono un piccolo sottoinsieme dei prompt che ho utilizzato, che rispondono a queste caratteristiche:
- sono successivi alla data di creazione di questa pagina, che è il giorno in cui ho scoperto che esiste [la slash page "/ai"](https://slashpages.net/#ai) e ho deciso di averne una qui;
- mi sono ricordato di appuntarli qui dentro, magari durante l'attesa del risultato;
- sono significativi, cioè un minimo articolati e diversi da quelli già presenti, e credo interessanti come esempi per capire come ho pilotato le AI per migliorare questo sito.



## Implementazione standard IndieWeb
_(prompt costruito con Gemini ed eseguito da GitHub Copilot in VSCode)_  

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



## Modifiche alla homepage raffaelebianco.it
Riguardo ai link mostrati in questa pagina: 
- aggiungi le mie slashpages con l'icona più significativa (presa dalla stessa fonte delle altre icone presenti): /slashpages, /about, /now, /support, /uses.
- mostrali in almeno 2 colonne che abbiano lo stesso numero di elementi.
- su layout mobile orizzontale, impagina i link in 3 o 4 colonne: l'obiettivo è avere le icone più grandi per aumentare l'ergonomia.
- mostra per primi i link: blog, github, paypal, wishlist. Raggruppa i rimanenti link in queste categorie, visualizzando il raggruppamento a schermo e seguendo questo ordine:
  - slashpages: /slashpages, /about, /now, /support, /uses
  - media: yt, soundcloud, yt music
  - social: mastodon, bluesky, fb, ig, linkedin.



## Risorse in locale, layout responsive
- Per tutte le resources caricate da altri siti (es. fontawesome), scarica il file in locale e referenzia quello. Verifica che l'aspetto estetico del sito non sia cambiato alla fine di questo task, su tutti i layout responsive presenti.
- Quando Y viewport < 330 circa (trova tu il range corretto), parte del contenuto viene tagliato fuori dalla viewport.
- Quando viewport = 772x716 circa (trova tu i range corretti), vengono mostrate solo le icone dei link anche se c'è spazio per i testi.
- Quando Y viewport < 288 circa (trova tu il range corretto), i testi dei link spariscono e restano icone piccole e poco ergonomiche. 
Non va bene: fixa questi casi in modo che sia tutto ben leggibile e utilizzabile da mobile.



## Indentazioni, menu mobile, sottomenu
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



## Apertura main menu automatica
Fai in modo che quando una url viene richiamata con suffisso "?menu=open" porti alla relativa pagina e apra il mainmenu come se ci avessi fatto click. 
Dammi anche una seconda opzione con la quale espandere una specifica voce del mainmenu che abbia sottovoci di livello più basso (come oggi è "/slashes"), così che l'utente con un tap arrivi direttamente alla pagina, con mainmenu aperto, e voce espansa.



## Nuovo stile per immagini di copertina
Post e pagine: Immagini di copertina: invece di mostrarle intere prima del titolo, mostrale come sfondo al testo. Il testo può iniziare in alto, nella stessa posizione che avrebbe se la pagina non avesse immagine di copertina. Mostra l'immagine di copertina traslata a destra nel suo div contenitore di circa il 25% della larghezza del div, con un gradiente diagonale di opacità da 0% in basso a sinistra a 100% in alto a destra, così da agevolare la lettura del testo. 



## Ricerca arricchita con tassonomie
_(prompt costruito con Gemini ed eseguito da GitHub Copilot in VSCode)_  

Contesto:  
Sto lavorando su un blog Hugo basato sul tema `hugo-theme-stack`. Attualmente la pagina di ricerca genera un file `index.json` (via output format di Hugo) e utilizza il TypeScript/JavaScript nativo del tema (`assets/ts/search.ts` o equivalente compilato) per eseguire la ricerca full-text lato client.

Obiettivo:  
Estendere la ricerca attuale per supportare la **multiselezione interattiva di Categorie e Tag** tramite controlli cliccabili nel form di ricerca, permettendo all'utente di scegliere la logica **AND / OR** indipendentemente per ciascuna tassonomia, combinando tutto in **AND globale** con la ricerca full-text già esistente.

Requisiti tecnici e funzionali:

1. **Verifica ed estensione di `index.json` (Template Hugo)**:
   - Individua il template che genera `index.json` (es. `layouts/_default/index.json` o `layouts/page/search.json`).
   - Assicurati che ogni oggetto articolo nel JSON includa gli array `categories` e `tags` (es. `["Tech", "Linux"]`), restituendo sempre un array vuoto `[]` (mai `null`) se l'articolo non ha categorie o tag.

2. **UI dei filtri e selettori AND/OR (`layouts/page/search.html` o partial equivalente)**:
   - Sotto l'input di ricerca testuale, aggiungi due sezioni distinte: **Categorie** e **Tag**.
   - In cima a ciascuna sezione, accanto all'etichetta ("Categorie" e "Tag"), inserisci un controllo compatto per scegliere la modalità logica della singola tassonomia:
     - **Categorie**: switch/segmented control `TUTTE (AND)` | `ALMENO UNA (OR)` (default: `OR` oppure `AND` facilmente leggibile).
     - **Tag**: switch/segmented control `TUTTI (AND)` | `ALMENO UNO (OR)` (default: `AND`).
   - Popola i chip cliccabili (`<button type="button" aria-pressed="false">`) estraendo dinamicamente via JS i valori univoci presenti in `index.json` (ordinati alfabeticamente, opzionalmente con contatore articoli), così da evitare tassonomie vuote o disallineate.
   - Usa lo stile CSS nativo del tema Stack (variabili `--card-background`, `--accent-color`, `--card-text-color-main`, `--border-color`), garantendo area cliccabile comoda sia per mouse che per tap su smartphone.
   - Aggiungi un pulsante "Azzera filtri" visibile solo quando almeno una categoria, un tag o una query testuale sono attivi.

3. **Logica di filtro in TypeScript/JavaScript (`assets/ts/search.ts`)**:
   - Mantieni intatta la logica di ricerca full-text esistente.
   - Gestisci lo stato dei filtri:
     - `selectedCategories: Set<string>` e `categoryMode: 'AND' | 'OR'`
     - `selectedTags: Set<string>` e `tagMode: 'AND' | 'OR'`
   - **Regola di combinazione**:
     - Un articolo viene mostrato se soddisfa **contemporaneamente (AND globale)** tutte e tre queste condizioni:
       1. **Full-text**: corrisponde alla query testuale (se la query testuale è vuota ma c'è almeno una categoria o un tag selezionato, restituisci comunque tutti gli articoli che passano i filtri tassonomici, senza richiedere testo).
       2. **Categorie** (se `selectedCategories.size > 0`):
          - Se `categoryMode === 'AND'`: l'articolo deve contenere **tutte** le categorie selezionate.
          - Se `categoryMode === 'OR'`: l'articolo deve contenere **almeno una** delle categorie selezionate.
       3. **Tag** (se `selectedTags.size > 0`):
          - Se `tagMode === 'AND'`: l'articolo deve contenere **tutti** i tag selezionati.
          - Se `tagMode === 'OR'`: l'articolo deve contenere **almeno uno** dei tag selezionati.
   - Ricalcola e renderizza i risultati immediatamente ad ogni click su un chip, cambio di modalità `AND`/`OR` o digitazione nel campo testo.

4. **Sincronizzazione URL (Query String)**:
   - Sincronizza lo stato attivo nell'URL con `history.replaceState` usando parametri puliti:
     `?q=...&cat=cat1,cat2&catMode=and|or&tag=tag1,tag2&tagMode=and|or`
   - All'apertura della pagina, leggi i parametri dall'URL e ripristina automaticamente testo, chip selezionati, selettori `AND`/`OR` e risultati filtrati.

5. **Vincoli di implementazione**:
   - Usa esclusivamente TypeScript/JavaScript vanilla (nessuna libreria esterna).
   - Non modificare i file dentro `themes/hugo-theme-stack/`: crea invece gli override nelle cartelle `layouts/` e `assets/` della root del progetto.
   - Prima di scrivere codice, ispeziona la struttura del workspace per individuare i percorsi esatti dei file di ricerca del tema.

_Iterazioni successive di rifinitura:_
- se non esistono tag, allora non mostrare il selettore dei tag.
- sul selettore delle categorie, riporta per ciascuna il colore che vedo anche nel widget nella home.
- anche su layout piccoli, mostra sempre nella pagina della ricerca tutti i pulsanti di categorie e tag, senza costringerli in un contenitore che possa diventare troppo piccolo e obbligare allo scrolling
- aggiungi una icona a forma di X rossa sul bottone "AZZERA FILTRI"



## Gestione granulare delle syndications

Frontmatter: il tag "outputs" governa già l'uscita del post nel feed RSS.  
Abbiamo introdotto il tag "syndicate: true/false" per governare l'uscita su RSS, Mastodon, Bluesky.  
Voglio che le syndication su Mastodon e Bluesky diventino due nuove opzioni "Mastodon" e "Bluesky" sotto al tag "outputs".  

A questo punto, il tag "syndicate" non servirà più, quindi cancella la logica che lo gestisce, perché non voglio codice inutile in giro per i file sorgente.  

In tutti i file .md che che contengono il tag "syndicate: true", rimuovilo; nei file .md che hanno "syndicate: false", imposta opportunamente il tag "outputs" senza le voci per RSS, Bluesky e Mastodon.  

Modifica opportunamente DOCUMENTAZIONE.md per descrivere il tutto.
Modifica anche archetypes/default.md in modo che includa tutte le possibilità sotto al tag "outputs", mantenendo le righe commentate.
