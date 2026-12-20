---
title: "CHEATSHEET"
description: "CHEATSHEET"
date: 2026-12-19
lastmod: 2026-12-19
slug: "CHEATSHEET"
image: "images/cover-CHEATSHEET.webp"
categories: 
  - "altro"
comments: true
readingTime: true
toc: true
outputs:
  - html # override rispetto al default, in questo modo questa pagina non finisce nel feed rss
menu:
  main:
    identifier: "template"
    parent: "slashes"
    weight: 100
    params:
      icon: "brain"
links:
  - title: Link title
    description: Link description
    website: https://www.link.org
    image: link-image.jpg
syndication:
  - "https://mastodon.uno/@raffaelebianco/?"
  - "https://bsky.app/profile/raffaelebianco.bsky.social/post/?"
  - "https://www.facebook.com/raffaelebianco/posts/?"
  - "https://www.threads.com/@raffaelebianc0/post/?"
  - "https://www.instagram.com/p/?"
  - "https://raffaelebianco.tumblr.com/post/?"
  - "https://x.com/RaffaeleBianco/status/?"
draft: true
---



> Info sulle slash pages: [Slashpages.net](https://slashpages.net)

Questo paragrafo apparirà come anteprima nella lista degli articoli.
<!--more-->
Questo testo sarà visibile solo nella pagina completa dell'articolo.

<!-- Rendering tasti -->
{{< tasto "Ctrl" >}}+{{< tasto "⬆️Shift" >}}+{{< tasto "Esc" >}} 

<!-- URL relativo (consigliato) -->
[Thinkpad]({{< relref "post/2023/thinkpad.md" >}})
[Thinkpad]({{< relref "thinkpad.md" >}})

<!-- URL assoluto -->
[Torna alla home]({{< ref "/" >}})

<!-- Mix tag HTML e Hugo -->
<a href='{{< ref "/categories/amarcord" >}}'>amarcord</a>

<!-- Immagine -->
![Didascalia immagine](images/file-immagine.jpg)  

<!-- Bottone -->
{{< bottone link="https://bottone.it" >}} Bottone! {{< /bottone >}}  

<!-- Shortcode -->
Slash pages:
{{< slashpages >}}

<!-- Blocchi di codice -->
{{< highlight go "linenos=inline,hl_lines=2" >}}
package main
import "fmt"
func main() {
    fmt.Println("Ciao Hugo!")
}
{{< /highlight >}}

<!-- YouTube (usa solo l'ID del video) -->
{{< youtube w7Ft2ymGmfc >}}

<!-- Tabella -->
| Comando | Descrizione |
| :--- | :--- |
| `hugo server -D` | Avvia il server locale includendo le bozze |
| `hugo new posts/mio-post.md` | Crea un nuovo articolo |
| `hugo` | Genera il sito statico nella cartella `/public` |