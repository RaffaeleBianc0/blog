# IndieWeb e Microformats2

Questa guida descrive le funzionalità IndieWeb attive nel blog Hugo e cosa serve fare per usarle. La configurazione principale si trova in `hugo.toml`; gli override del tema sono in `layouts/`.

## 1. Cose automatiche di cui non devo preoccuparmi

### Microformats2 nelle liste e negli articoli

Hugo genera i microformati durante la compilazione. Non occorre aggiungere classi HTML a mano ai post:

- Le liste e la homepage sono marcate come `h-feed`.
- Ogni card è un `h-entry` con titolo (`p-name`), URL (`u-url`), data di pubblicazione (`dt-published`) e riepilogo (`p-summary`).
- Gli articoli sono marcati come `h-entry`; il titolo, il contenuto, le categorie e le date usano rispettivamente proprietà come `p-name`, `e-content`, `p-category`, `dt-published` e, quando diversa dalla data di pubblicazione, `dt-updated`.

Il riepilogo della card usa il campo `description` se presente; altrimenti Hugo ricava un estratto dal contenuto.



### Link di identificazione e feed

Nell'`<head>` di ogni pagina vengono generati:

- i link `rel="webmention"` e `rel="pingback"` per il dominio configurato;
- un link `rel="me"` per ogni URL elencato in `params.indieweb.rel_me`;
- i link ai feed alternativi già forniti dal tema, incluso RSS.

I link social configurati nel menu del tema mantengono inoltre `rel="me"`.



### Webmention sugli articoli

Ogni pagina articolo include automaticamente:

- il caricamento lato browser delle menzioni ricevute per il permalink corrente, tramite l'API di webmention.io; le menzioni sono raggruppate per like, repost e risposte/menzioni;
- all'interno di ogni gruppo le menzioni sono suddivise per piattaforma, una per riga: l'icona locale della piattaforma (o un globo per quelle non riconosciute) precede i due punti e le voci separate da virgole; per ogni autore sono mostrati la foto profilo e il nome, oppure l'icona della piattaforma se la foto manca o non viene caricata;
- i «Mi piace» rimandano al profilo dell'autore, se disponibile, altrimenti alla sorgente della menzione; i repost rimandano prima alla pagina sorgente del repost (`wm-source`), così si apre il repost nel profilo dell'autore e non il contenuto originale citato; risposte e menzioni mantengono il link alla propria sorgente;
- i link che dichiarano gli endpoint Webmention e Pingback, come descritto sopra.



### H-card dell'autore

Ogni articolo mostra un link autore compatto con `rel="author"` e le classi `p-author h-card`, usando `params.author.name` e `params.author.url`. Non vengono aggiunte foto o link social sotto ogni contenuto. Il partial `layouts/_partials/h-card.html` resta disponibile per comporre un profilo MF2 più completo usando `params.author` e `params.indieweb.rel_me`; non è inserito automaticamente e può essere aggiunto intenzionalmente al template di una pagina profilo, ad esempio:

```go-html-template
{{ partial "h-card.html" . }}
```



## 2. Cose di cui devo preoccuparmi

### Configurazione autore e dominio

In `hugo.toml` sono configurati i parametri dell'autore e IndieWeb. Aggiornarli quando cambiano i dati del profilo:

```toml
[params.author]
name = "Raffaele Bianco"
url = "https://www.RaffaeleBianco.it/"
photo = "img/avatar.png"
note = "Blog di Raffaele Bianco."
# Facoltativi: diventano p-locality e p-country-name nell'h-card
locality = "La tua città"
country = "Italia"

[params.indieweb]
domain = "www.RaffaeleBianco.it"
rel_me = [
  "https://github.com/RaffaeleBianc0",
  "https://youtube.com/RaffaeleBianco",
  "https://facebook.com/RaffaeleBianco",
  "https://instagram.com/RaffaeleBianc0",
  "https://linkedin.com/in/RaffaeleBianco",
]
```

- `domain` deve essere il dominio registrato e verificato sul proprio account webmention.io. Senza questa configurazione corretta gli endpoint generati e il recupero delle menzioni non funzionano come previsto.
- `rel_me` deve contenere solo profili esterni che si controllano e che identificano l'autore.
- `photo` è un'immagine sotto `assets/`; il valore d'esempio punta a `assets/img/avatar.png`.
- `locality` e `country` sono facoltativi. L'h-card diventa visibile solo se viene inclusa esplicitamente in un template.



### Campi facoltativi del front matter

Per i post ordinari non è necessario compilare campi IndieWeb aggiuntivi.  
Aggiungere solo quello o quelli adatti al significato del post.  
I valori possono essere un URL singolo oppure una lista di URL.
I riferimenti mostrano l'icona della piattaforma riconosciuta (o un'icona di link generica) e l'URL senza `http://`, `https://` e `www.`, mantenendo il collegamento all'indirizzo completo.

#### Risposta a un contenuto

Usare `in_reply_to` per indicare il contenuto a cui si sta rispondendo:

```yaml
in_reply_to: "https://example.org/post-a-cui-rispondo/"
```

Produce un riferimento `u-in-reply-to`.
Il riferimento viene mostrato sotto l'articolo con il titolo «In risposta a», seguito dall'URL linkato su una riga separata.

#### Like

Usare `like_of` quando il post esprime un apprezzamento per un altro contenuto:

```yaml
like_of: "https://example.org/articolo-che-mi-piace/"
```

Produce un riferimento `u-like-of`.
Il riferimento viene mostrato sotto l'articolo con il titolo «Mi piace», seguito dall'URL linkato su una riga separata.

#### Repost

Usare `repost_of` per indicare il contenuto che si sta ripubblicando:

```yaml
repost_of: "https://example.org/post-da-ripubblicare/"
```

Produce un riferimento `u-repost-of`.
Il riferimento viene mostrato sotto l'articolo con il titolo «Repost», seguito dall'URL linkato su una riga separata.

#### Bookmark

Usare `bookmark_of` per segnalare una pagina salvata:

```yaml
bookmark_of: "https://example.org/pagina-da-salvare/"
```

Produce un riferimento `u-bookmark-of`.
Il riferimento viene mostrato sotto l'articolo con il titolo «Bookmark», seguito dall'URL linkato su una riga separata.

#### Syndication

Usare `syndication` per collegare le copie dello stesso post pubblicate altrove:

```yaml
syndication:
  - "https://social.example/mio-post"
  - "https://altro.example/mio-post"
```

Ogni URL viene pubblicato come link `u-syndication` con `rel="syndication"`.
I link riconosciuti mostrano l'icona della piattaforma; per gli altri viene usata un'icona generica.

Il campo `outputs` controlla indipendentemente pagina HTML, feed RSS e pubblicazione
automatica su Mastodon e Bluesky. Se omesso, sono tutti abilitati. Quando è presente,
elenca tutte le destinazioni desiderate, includendo `HTML` per pubblicare la pagina:

```yaml
outputs:
  - HTML
  - RSS
  - Mastodon
  - Bluesky
```

Per esempio, `outputs: [HTML, Mastodon]` esclude il post dall'RSS e da Bluesky,
ma lo pubblica su Mastodon; `outputs: [HTML]` lo esclude da tutte e tre le destinazioni.
Le pubblicazioni social richiedono la pagina HTML e avvengono tramite GitHub Actions,
indipendentemente dall'inclusione nel feed RSS.

#### Data di ultima modifica

Per specificare manualmente la data di modifica, ad esempio quando non si vuole affidare la data a Git o alla data del file:

```yaml
lastmod: "2026-12-05"
```

La data viene mostrata solo se diversa dalla data di pubblicazione.



#### Esempio completo di front matter

Un esempio di risposta con una copia pubblicata anche su un altro servizio:

```yaml
---
title: "Una risposta"
date: "2026-12-05"
lastmod: "2026-12-05"
categories:
  - "tecnologia"
description: "Un breve riepilogo mostrato nella card."
in_reply_to: "https://example.org/post-a-cui-rispondo/"
syndication:
  - "https://social.example/mio-post"
---

Testo della risposta. Inserire nel contenuto un link al post a cui si risponde.
```

I campi di esempio vanno adattati al post effettivo; non è necessario inserire `in_reply_to` o `syndication` se non sono pertinenti.



### Uso delle Webmention

#### Ricevere menzioni

1. Registrare e verificare il dominio configurato in `params.indieweb.domain` su webmention.io.
2. Pubblicare o ricompilare il sito: gli endpoint Webmention e Pingback sono aggiunti automaticamente all'head.
3. Quando webmention.io riceve menzioni per il dominio, le pagine articolo tentano di recuperarle dal browser e mostrano quelle pertinenti al permalink visitato.

La visualizzazione richiede una connessione del browser all'API di webmention.io. Se non ci sono menzioni, non vengono mostrati gruppi vuoti.



#### Inviare una menzione

Se vuoi inviare una Webmention, pubblica prima la pagina `source` con un link al contenuto `target`, poi usa un client o un servizio di invio fidato che inoltri la coppia `source`/`target` all'endpoint Webmention del destinatario.  
Il destinatario deve supportare Webmention e può rifiutare richieste non valide.  
Non aggiungere un form HTML aperto senza protezioni server-side: i controlli del browser non fermano bot e richieste automatizzate.



#### Esempio di interazione tra il blog e un altro sito

Supponiamo che tu voglia rispondere a un articolo su `https://blog-altrui.example/articolo/`.

1. **Scrivi e pubblichi la risposta sul tuo blog**, per esempio a `https://www.RaffaeleBianco.it/blog/p/risposta/`. Nel contenuto inserisci un link all'articolo originale e nel front matter imposta `in_reply_to` con il suo URL.
2. **Invii la Webmention con un client fidato**, usando la risposta pubblicata come `source` e `https://blog-altrui.example/articolo/` come `target`.
3. **webmention.io inoltra la notifica** all'endpoint Webmention dichiarato dal sito destinatario. Il sito destinatario può verificare che la pagina `source` esista e che rimandi al proprio articolo `target`; se supporta Webmention, registra la risposta.
4. **L'autore del sito destinatario vede la risposta** tra le menzioni del proprio articolo, secondo le funzionalità offerte dal suo sito.
5. **La conversazione può tornare sul tuo blog:** l'altro autore pubblica una risposta con un link al tuo articolo, poi invia una Webmention indicando la sua pagina come `source` e il tuo articolo come `target`.
6. **webmention.io riceve e memorizza la menzione per il tuo dominio.** Quando un visitatore apre il tuo articolo, il browser interroga l'API di webmention.io per quel permalink e mostra la menzione nel gruppo appropriato, ad esempio “Risposte e menzioni”.

In breve, `source` è sempre la pagina che contiene il riferimento e `target` è la pagina a cui quel riferimento punta. Il link deve essere presente nella pagina sorgente: il solo campo `in_reply_to` non sostituisce il link nel testo. Gli URL d'esempio sono fittizi; l'inoltro e la visualizzazione dipendono dal supporto Webmention del sito coinvolto e dalla configurazione del dominio su webmention.io.


### Pubblicare automaticamente i nuovi post su Mastodon e Bluesky

Il repository genera il feed RSS della homepage a:

```text
https://www.RaffaeleBianco.it/blog/index.xml
```

Gli indici `mastodon.json` e `bluesky.json` generati nella stessa directory
selezionano separatamente i post destinati a ciascun social, anche quando non
sono inclusi nell'RSS.

Il workflow `.github/workflows/deploy.yml` parte con un push su `main` o manualmente su `main`. Compila Hugo, pubblica via FTP e condivide i nuovi post su Mastodon tramite Bridgy e su Bluesky:

```text
build -> deploy -> publish-mastodon
                -> prepare-bluesky -> publish-bluesky (matrice: un job per post)
```

I due rami social sono indipendenti dopo il deploy. Il ramo Mastodon usa il servizio Micropub/Bridgy solo come trasporto e mantiene nel workflow il nome `publish-mastodon`. La matrice Bluesky esegue un job alla volta, ma GitHub non garantisce l'ordine dei job; `fail-fast: false` evita che un post fallito cancelli gli altri. Una matrice conviene perché i post sono variabili e rilanciabili singolarmente; FTP e Mastodon restano job espliciti perché hanno funzioni e dipendenze diverse.

Il testo pubblicato contiene il titolo seguito da due punti, la descrizione e l'URL permanente originale, ciascuno su una riga. La descrizione viene omessa interamente se le tre righe non rimangono sotto il limite del social; se non entrano neppure titolo e URL, il job fallisce prima di prenotare o inviare il post. Mastodon riceve inoltre la copertina come allegato `photo`; Bluesky riceve la copertina come media e può omettere la descrizione indipendentemente da Mastodon. Bluesky crea automaticamente il collegamento dall'URL presente nel testo; i link preview sono disabilitati dall'uso della media. Nessuno dei due flussi usa URL shortener.

Punti da controllare:

- L'[API di mastodon.uno](https://mastodon.uno/api/v2/instance) indica un limite di 500 caratteri e 23 caratteri per URL; Bluesky limita il testo a 300 grafemi e 3.000 byte UTF-8. Il controllo Mastodon conta il permalink del blog riconoscibile come 23 caratteri e usa i pesi Unicode del trasporto Bridgy, che può troncare il testo prima dell'invio. Gli altri URL sono conteggiati prudenzialmente almeno per intero: la descrizione può quindi essere esclusa anche se Mastodon da solo l'avrebbe accettata. Se i limiti cambiano, aggiornare gli script.
- L'URL viene inviato come testo piano. Mastodon e Bluesky dovrebbero riconoscere autonomamente un URL HTTPS originale, ma possono differire nella resa dell'autolink.
- La copertina deve essere raggiungibile pubblicamente durante il passaggio di Bridgy/Micropub e durante l'upload di Bluesky; altrimenti il singolo job fallisce e resta da recuperare manualmente.

#### Dati e rilanci

- `build` trasferisce `public/` come artifact `hugo-site-<run_id>-<attempt>`; `prepare-bluesky` trasferisce le copertine come `bluesky-covers-<run_id>-<attempt>` e passa la matrice come output. Retention richiesta: 30 giorni, soggetta al limite del repository. Non servono cache o disco condiviso.
- Un rilancio usa lo stesso commit originale. GitHub rilancia anche i job dipendenti, mantenendo gli output dei job non rilanciati: così i consumer usano il nome dell'artifact prodotto dal tentativo corretto. Se l'artifact è scaduto o cancellato occorre rilanciare il produttore, se il run è ancora rilanciabile, oppure avviare un nuovo workflow.
- Un controllo confronta il commit originale con `main`, ignorando solo i registri di syndication: se la sorgente è cambiata o la storia è stata riscritta, il vecchio run fallisce invece di sovrascrivere il sito più recente. Un push durante un deploy già avviato non può interrompere atomicamente FTP: il run successivo deve completare l'aggiornamento.
- I run condividono un gruppo di concurrency e non interrompono quello in corso. Per impostazione GitHub resta in attesa al massimo un run: un nuovo run può sostituire quello già in coda. La sincronizzazione FTP conserva il proprio stato sul server; dopo un errore verificare il sito e rilanciare `deploy`. Non viene usata l'opzione distruttiva `dangerous-clean-slate`.
- Non vengono creati release o tag. Hugo usa ancora `latest`, quindi rilanciare **build** può produrre risultati diversi; un rilancio del solo consumer usa invece lo stesso artifact.

#### Idempotenza social e intervento manuale

Prima dell'invio, il job registra su `main` una prenotazione in `.syndication-pending.json`; dopo il successo aggiunge l'URL al rispettivo `.mastodon-sent.txt` o `.bluesky-sent.txt` e rimuove la prenotazione. Gli aggiornamenti usano fetch e retry in caso di push concorrenti. Un URL già registrato nel nuovo log o nel precedente `.bridgy-sent.txt` non viene ripubblicato. Il vecchio file può essere mantenuto temporaneamente come compatibilità e eliminato solo dopo il primo push del nuovo nome.

Non esiste una transazione atomica fra Git e i servizi social: un timeout, un errore del servizio, un job interrotto o un push fallito dopo l'invio lasciano una prenotazione dall'esito incerto. I retry automatici dell'action Bluesky sono disabilitati per non ripetere una richiesta dall'esito incerto. Il rilancio si blocca per evitare duplicati, anche se la richiesta potrebbe non essere mai partita. Per recuperare:

1. Attendere la fine di tutti i run e controllare sul social se l'URL indicato è stato effettivamente pubblicato.
2. Aggiornare `main`: se pubblicato, aggiungere l'URL una sola volta al relativo file `*-sent.txt`; se non pubblicato, non aggiungerlo. In entrambi i casi rimuovere **solo** l'oggetto corrispondente da `.syndication-pending.json`, lasciando JSON valido (ad esempio `[]`).
3. Eseguire il commit con `[skip ci]`, fare push e rilanciare il job fallito. Se la sorgente è cambiata nel frattempo, avviare invece un nuovo run su `main`.

#### Checklist prima del commit

- Configurare i secret `FTP_SERVER`, `FTP_USERNAME`, `FTP_PASSWORD`, `BRIDGY_MICROPUB_TOKEN`, `BLUESKY_IDENTIFIER` e `BLUESKY_PASSWORD`; usare credenziali dedicate. Non salvarle nei file.
- Consentire al `GITHUB_TOKEN` di scrivere su `main` anche in presenza di branch protection/ruleset. Solo i job social richiedono `contents: write`; gli altri usano `contents: read`. Se il push è rifiutato, nessun nuovo invio viene tentato dopo una prenotazione fallita.
- Controllare i registri esistenti, gli eventuali post pendenti e l'accessibilità delle copertine; provare il recupero prima di inviare post reali. L'invio Mastodon/Bridgy fallisce se pagina o immagine non sono raggiungibili, così può essere rilanciato.
- Verificare quota e retention degli artifact, minuti runner e tempo aggiuntivo per i job separati. La matrice supporta al massimo 256 post per run. Installare le dipendenze con `python -m pip install -r .github/scripts/requirements.txt`, eseguire `python -m unittest discover -s .github/scripts -p 'test_*.py' -v` e una build Hugo.



## Aprire il mainmenu tramite URL

La voce `blog` contiene automaticamente le categorie in ordine alfabetico. Sulla home, all'apertura è espanso solo il sottomenu `/slashes`. Nelle altre pagine, quando lo spazio verticale lo consente, `/slashes` ha la precedenza nell'apertura automatica. I sottomenu restano comunque apribili manualmente; aprendone uno, gli altri si chiudono.

Per condividere un link che, una volta aperto su mobile, mostri subito il menu principale, aggiungere `?menu=open` all'URL della pagina:

```text
https://www.RaffaeleBianco.it/blog/uses/?menu=open
```

Per aprire anche una voce con sottovoci, aggiungere `expand` con il suo identificatore. Per esempio, `/slashes` ha `identifier = "slashes"`:

```text
https://www.RaffaeleBianco.it/blog/uses/?menu=open&expand=slashes
```

`expand=slashes` da solo apre comunque il menu su mobile. Per espandere il blog usare `expand=blog`; per un'altra voce, sostituire `slashes` con il suo identificatore. Su desktop il menu è già visibile: il parametro espande la voce richiesta senza attivare il comportamento di apertura mobile.
