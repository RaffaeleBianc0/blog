Mica scrivo granché.  
Comunque scrivo.  

_Questo è il repo del mio blog, realizzato con [Hugo](https://gohugo.io)._  
_Lo trovi online su [RaffaeleBianco.it/blog](https://www.RaffaeleBianco.it/blog)._

## Ricerca

La pagina di ricerca combina il testo con i filtri per categorie e tag. I chip sono ricavati dagli articoli nell'indice; il selettore dei tag appare solo quando esistono tag. Le categorie sono in OR e i tag in AND per impostazione iniziale, con modalità modificabili separatamente. «Azzera filtri» ripristina anche le modalità iniziali.

Lo stato è condivisibile tramite `q`, `cat`, `catMode`, `tag` e `tagMode` nella query string; il precedente parametro `keyword` resta compatibile. Le modalità predefinite sono omesse dall'URL. Nomi contenenti virgole o percentuali sono codificati per evitare ambiguità.

## Categorie

Il contenuto Markdown dopo il front matter di `content/categories/<categoria>/_index.md`, se presente, appare nel box dell'intestazione sotto la descrizione e prima delle card dei post.
Un separatore viene aggiunto automaticamente prima del contenuto, a meno che questo inizi già con una linea di separazione.

## Feed RSS

Gli shortcode `{{< rss-feed-generale >}}`, `{{< rss-feed-sezioni >}}` e `{{< rss-feed-categorie >}}` mostrano rispettivamente il feed generale, quelli delle sezioni e quelli delle singole categorie. Gli elenchi sono ordinati alfabeticamente, seguono gli output RSS configurati in Hugo e si aggiornano con i contenuti. Sono utilizzati nella pagina `/follow/` e possono essere inseriti indipendentemente anche in altre pagine Markdown.
