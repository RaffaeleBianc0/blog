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
- per ogni menzione viene mostrata l'icona locale della piattaforma (o un globo come fallback), la foto profilo quando disponibile e il nome; le voci sono separate da virgole e non usano elenchi puntati;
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

#### Risposta a un contenuto

Usare `in_reply_to` per indicare il contenuto a cui si sta rispondendo:

```yaml
in_reply_to: "https://example.org/post-a-cui-rispondo/"
```

Produce un riferimento `u-in-reply-to`.

#### Like

Usare `like_of` quando il post esprime un apprezzamento per un altro contenuto:

```yaml
like_of: "https://example.org/articolo-che-mi-piace/"
```

Produce un riferimento `u-like-of`.

#### Repost

Usare `repost_of` per indicare il contenuto che si sta ripubblicando:

```yaml
repost_of: "https://example.org/post-da-ripubblicare/"
```

Produce un riferimento `u-repost-of`.

#### Bookmark

Usare `bookmark_of` per segnalare una pagina salvata:

```yaml
bookmark_of: "https://example.org/pagina-da-salvare/"
```

Produce un riferimento `u-bookmark-of`.

#### Syndication

Usare `syndication` per collegare le copie dello stesso post pubblicate altrove:

```yaml
syndication:
  - "https://social.example/mio-post"
  - "https://altro.example/mio-post"
```

Ogni URL viene pubblicato come link `u-syndication` con `rel="syndication"`.
I link riconosciuti mostrano l'icona della piattaforma; per gli altri viene usata un'icona generica.

#### Data di ultima modifica

Per specificare manualmente la data di modifica, ad esempio quando non si vuole affidare la data a Git o alla data del file:

```yaml
lastmod: "2026-12-05"
```

La data viene mostrata solo se diversa dalla data di pubblicazione.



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

Il workflow GitHub Actions pubblica il sito dopo un push su `main`, ma **al momento non pubblica direttamente sui social**. Per automatizzare la condivisione senza inserire credenziali nel repository, si può usare un servizio RSS-to-social come Zapier. Zapier offre un trigger [RSS](https://zapier.com/apps/rss/integrations) e le azioni [Bluesky](https://zapier.com/apps/bluesky/integrations) “Create Post” e [Mastodon / Fediverse by Unshape](https://zapier.com/apps/mastodon-fediverse-by-unshape-ca/integrations) “Create Post”.  
La disponibilità delle azioni e le condizioni del piano possono cambiare: controllare i dettagli nel proprio account prima di attivare l'automazione.



#### Configurazione

1. Crea un'automazione (Zap) con trigger **RSS by Zapier → New Item in Feed** e inserisci l'URL del feed qui sopra.
2. Collega l'account Bluesky e aggiungi l'azione **Bluesky → Create Post**.
3. Aggiungi una seconda automazione con lo stesso trigger RSS e l'azione del connettore Mastodon/Fediverse, oppure aggiungi una seconda azione allo stesso Zap se il piano lo consente.
4. Per il testo, usa una formula semplice, ad esempio:

   ```text
   {{title}}
   {{link}}
   ```

   In alternativa, aggiungi un estratto breve (`description` del feed) e il link permanente al post. Mantieni il testo entro i limiti della piattaforma e dell'istanza Mastodon; Bluesky consente post fino a 300 grapheme (caratteri percepiti). Non pubblicare l'intero contenuto dell'RSS senza averne prima verificato lunghezza e formattazione.
5. Testa ogni automazione con un post pubblicato, controlla il testo risultante sui due profili e poi abilitala.

Il trigger parte quando il feed pubblico viene aggiornato: perciò la sequenza è **pubblicazione del sito → aggiornamento RSS → rilevamento del nuovo elemento → post social**. Gli elementi già pubblicati possono essere riletti durante la configurazione iniziale; usa l'opzione di deduplicazione del trigger e verifica il comportamento prima di abilitare l'automazione, per evitare di ripubblicare articoli vecchi. Non inserire bozze nel feed e non inviare post social da una build locale.



#### Accesso e sicurezza

- Collega gli account tramite l'autorizzazione fornita dal connettore. Se viene richiesto un token o una password applicativa, usa credenziali dedicate/revocabili e non la password principale dell'account.
- Non inserire token Mastodon o password applicative Bluesky in `hugo.toml`, nel front matter o in file versionati. Il servizio di automazione deve conservarli nel proprio archivio sicuro.
- Ricorda che il servizio scelto riceverà l'URL e i dati pubblici degli articoli e avrà il permesso di pubblicare sugli account collegati. Revoca l'accesso dal social se smetti di usare l'automazione.



### Esempio completo di front matter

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


## Aprire il mainmenu tramite URL

Per condividere un link che, una volta aperto su mobile, mostri subito il menu principale, aggiungere `?menu=open` all'URL della pagina:

```text
https://www.RaffaeleBianco.it/blog/uses/?menu=open
```

Per aprire anche una voce con sottovoci, aggiungere `expand` con l'identificatore della voce configurato in `hugo.toml`. Per esempio, `/slashes` ha `identifier = "slashes"`:

```text
https://www.RaffaeleBianco.it/blog/uses/?menu=open&expand=slashes
```

`expand=slashes` da solo apre comunque il menu su mobile. Per espandere un'altra voce, sostituire `slashes` con il suo identificatore. Su desktop il menu è già visibile: il parametro espande la voce richiesta senza attivare il comportamento di apertura mobile.
