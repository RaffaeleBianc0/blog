---
title: '{{ replace .File.ContentBaseName "-" " " | title }}'
description: "CHEATSHEET"
date: '{{ .Date }}'
lastmod: '{{ .Date }}'
slug: '{{ .File.ContentBaseName }}'
image: 'images/cover-{{ .File.ContentBaseName }}.webp'
categories: 
  - "altro"
comments: true
readingTime: true
toc: true
# outputs:
#   - html # decommenta per escludere la pagina dal feed RSS
# menu:
#   main:
#     identifier: '{{ .File.ContentBaseName }}'
#     parent: "slashes"
#     weight: 100
#     params: { icon: "brain" }
# links:
#   - title: "Link title"
#     description: "Link description"
#     website: "https://www.link.org"
#     image: "images/link-image.jpg"
# syndication:
#   - "https://mastodon.uno/@raffaelebianco/?"
#   - "https://bsky.app/profile/raffaelebianco.bsky.social/post/?"
#   - "https://www.facebook.com/raffaelebianco/posts/?"
#   - "https://www.threads.com/@raffaelebianc0/post/?"
#   - "https://www.instagram.com/p/?"
#   - "https://raffaelebianco.tumblr.com/post/?"
#   - "https://x.com/RaffaeleBianco/status/?"
# syndicate: false # Esclude il post dai feed RSS e dalla pubblicazione automatica sui social
syndicate: true
draft: true
---


> [!NOTE] (blu 📝)
> [!TIP] (verde 💡)
> [!IMPORTANT] (viola 📌)
> [!WARNING] (giallo ⚠️)
> [!CAUTION] (rosso 🚨)
(cfr. themes\hugo-theme-stack\demo\content\post\Markdown Syntax\index.md)

> Info sulle slash pages: [Slashpages.net](https://slashpages.net)

Questo paragrafo apparirà come anteprima nella lista degli articoli.
<!--more-->
Questo testo sarà visibile solo nella pagina completa dell'articolo.

<!-- Rendering tasti -->
<kbd>⬆️Shift</kbd>+<kbd>H</kbd>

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
