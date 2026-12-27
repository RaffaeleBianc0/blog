---
title: "Igiene digitale"
description: "Come mi prendo cura dei miei dati, e perché dovremmo farlo tutti"
date: 2026-09-12
lastmod: 2026-12-17
categories: 
  - "tecnologia"
image: "images/cover.jpg"
draft: false
---

Nel [post sul "digital detox"]({{< ref "digital-detox.md" >}}) avevo scritto cosa faccio per la mia igiene digitale **"interna"**, cioè la cura delle proprie facoltà fisiche e mentali nel rapporto col digitale.  
Qui invece scrivo cosa faccio per la mia igiene digitale **"esterna"**, cioè la cura dei miei dati, che stanno "lì fuori" appunto, distribuiti tra dispositivi e cloud.  



# TL;DR
Tutti noi possediamo dati digitali, e proteggerli da errori, furti, danneggiamenti, smarrimenti è una priorità: ti racconto di cosa faccio con password, 2FA, SPID/CIE, cifratura dei dispositivi, backup, profilazione, pagamenti, ed eredità digitale.



# Introduzione
Il tema è **importante e sottovalutato** secondo me: dovrebbe far parte della conoscenza di chiunque abbia un accesso a internet, anche tua mamma con lo smartphone, anche tuo nonno col tablet.  
Dovrebbe essere ovvio, perché da qualche decennio _"il digitale"_ è pervasivo, l'esempio nº1 è lo smartphone che ci serve per identità banca investimenti pagamenti antifurto serrature telecamere documenti amici ricordi appuntamenti lavoro appunti musica... c'è dentro la gran maggioranza delle cose della vita.  

Perché è così centrale?  
Perché la digitalizzazione rende molto più pratica ed efficace qualunque gestione di informazioni, nessuna esclusa.  
Prendi per esempio i tuoi documenti cartacei: possono danneggiarsi col tempo, puoi perderli, e li hai in un posto solo anche quando ti servono altrove.  
Invece quelli digitali li puoi archiviare ordinatamente, sono ricercabili, li puoi duplicare N volte e depositare in più posti accessibili con tutti i tuoi dispositivi via internet, e così facendo non possono essere compromessi da alcuna catastrofe naturale né da alcun malintenzionato - a condizione di **applicare una corretta _igiene digitale_**, che è il punto di questo post.  

Sono convinto che manchi consapevolezza su **come proteggersi dagli eventi brutti**: danneggiamento, smarrimento o furto del dispositivo, e furto di credenziali, che per inciso non è un'evenienza così remota perché è già accaduto ai database degli account utente di Meta, Linkedin, Twitter, Yahoo, Adobe, Sony, Uber, Canva, LastPass, AT&T, T-Mobile, e chissà quanti altri rimasti in silenzio, e chissà quanti altri ancora che non se ne sono nemmeno accorti.  
I furti di dati avvengono soprattutto sui server delle aziende di cui sei cliente, e telefono e PC si possono rompere/perdere/rubare. I fianchi esposti sono tanti.  

Pensa a questi scenari per esempio:

* Sei all'estero, hai con te portafoglio e smartphone. Vieni aggredito e scippato. **Nel telefono c'era mezza vita**, 5000 foto che non sei sicuro che siano tutte backuppate, tutti i contatti, una nota con dentro tutte le tue password leggibili, le app della banca, lo SPID, e tante altre cose.  
Poco probabile? [Qui](https://www.phonearena.com/news/iphone-passcode-thief-reveals-secrets_id153697) parlano di un tizio che ha rubato il telefono a centinaia di persone, riuscendo a sottrarre loro una cifra totale stimata tra 1 e 2 milioni di dollari prima di essere beccato.  

* Un team di hacker acquista nel dark web il database degli account di Linkedin, che era stato già sottratto nel 2012. C'è dentro anche il tuo account. La tua password Linkedin era la stessa fin da quando hai creato l'account, **non la hai mai cambiata**, è quella che usi sempre per le "cose poco importanti", quella lì breve e facile, la hai usata anche su Facebook, Twitter, il sito del fantacalcio e altri 40-50 posti che nemmeno ricordi. Un amico ti scrive che stanno uscendo post strani a nome tuo su Facebook, con un sacco di tag. Provi ad accedere ma ti hanno già rubato l'account perché email e password sono le stesse che hai usato su Linkedin e gli hacker hanno fatto "credential stuffing" e ti hanno già cambiato la password dappertutto in pochi secondi. Peccato quella volta non aver attivato **la 2FA perché era tanto scomoda**. Lo smartphone ti segnala che devi rifare l'autenticazione Google: ti hanno cambiato la password anche lì, cavoli ti eri ripromesso di modificarla qualche mese fa e te ne sei dimenticato, e adesso non accedi più a GMail. SPID banca posta ospedale e tutti i tuoi account hanno _quello_ come tuo indirizzo email di riferimento. Ci sono dentro 15 anni di email archiviate, ma soprattutto con lo stesso account si accede al tuo calendario, alle tue foto, ai tuoi indirizzi di casa e lavoro, a tutti i tuoi file in Google Drive. Su Linkedin pubblicano una foto molto ambigua usando il tuo account rubato, e taggando l'azienda per cui lavori. Il tuo capo ti telefona.  
Tutto questo casino solo per colpa di una password sempliciotta che usi da anni ovunque.

**"Paranoia"** dici?  
Io dico che la chiami così solo fino a quando non ti capita, e preferisco fare il possibile per evitarlo.  
E succede davvero, i tuoi dati sono "sempre in pericolo", non è mica teoria astratta: le ho ricevute le chiamate dell'amico che "non si avvia più il computer, devo finire di scrivere la tesi di laurea e ce la ho solo dentro lì", oppure "ho rotto il telefono, come recupero tutte le foto?", o ancora "credo di avere un virus, cosa devo fare?", non ci sono solo gli hacker cattivi, ma la protezione di fondo necessaria a prevenire i casini è praticamente la stessa.

Sotto scrivo delle soluzioni che ho adottato.  
Ho iniziato tanti anni fa a documentarmi e ad applicare quello che imparavo, e sto migliorando ancora qualcosa ogni tanto perché il tema mi appassiona.  
Non è un percorso facilissimo se lo affronti tutto insieme; ma fatto un pezzetto alla volta diventa un progetto personale secondo me importante.  
L'obiettivo alla fine è sempre **stare meglio**, cioè più tranquillo, più sicuro, e per alcuni aspetti anche più _comodo_.  

Si parte!



# Dispositivi 

## Password + fingerprint
Questo è un pilastro essenziale da sistemare prima di procedere con i prossimi capitoli.

Come sblocchi il tuo cellulare?  
Do' per scontato che tu non stia usando il semplice swipe senza alcuna protezione.  
Se sblocchi il cellulare con un gesto sulla griglia 3x3 come si faceva con i primissimi smartphone, o scrivendo il tuo anno di nascita o quattro zeri, hai scelto contemporaneamente una cosa _scomoda_ e decisamente _poco sicura_, cioè hai scelto tutti gli svantaggi.  

Devi scegliere un **PIN di almeno 6 cifre**, meglio 8-10 se il dispositivo te lo consente (alla brutta aggiungi qualche "0" all'inizio del tuo vecchio PIN da 4 cifre), o meglio ancora una **password alfabetica più lunga**, per esempio 2-3 parole consecutive (e così ottieni una buona **sicurezza**).  

Paura che sia scomodo? Sbagliato: _non digiterai quasi mai questo PIN/password_, perché attivi anche il **riconoscimento dell'impronta digitale** che ormai tutti i telefoni prevedono (e così ottieni il massimo della **praticità**, più veloce di così non si può).  
Io registro sempre più di un dito, in modo che sia comodo sbloccare il dispositivo sia quando lo impugni (pollice), sia quando è appoggiato alla destra (indice dx), sia quando è appoggiato alla sinistra (indice sx). Tre minuti in più appena acquistato il telefono, _migliaia_ di sblocchi comodi negli anni a seguire.  
L'impronta digitale è una specie di "sostituto" del PIN/password su quel dispositivo: ecco perché Android ti chiede di impostare obbligatoriamente PIN/password _prima_ dell'impronta.  

**RISULTATO**: userai sempre l'impronta, e raramente il telefono ti chiederà di digitare il PIN/password (es. una volta ogni 3 giorni, e ad ogni riavvio). Il potenziale ladro che sta per rubarti il telefono non potrà vedere facilmente cosa digiti sullo schermo _("shoulder surfing")_ prima di passare all'azione, e così non ti sblocca il telefono appena rubato, tutti i tuoi dati sono al sicuro, e hai la possibilità di rintracciare il telefono e di cancellare tutte le tue informazioni da remoto (vedi sotto).

Fai la stessa cosa **anche sul PC**: password lunga, magari facile da digitare ma _lunga_, è questa la cosa più importante, tanto ci metti un niente a scrivere 3-4 parole intere con una tastiera, e poi impronta digitale (se il tuo computer ha il sensore) - i motivi sono gli stessi di cui sopra.



## Find my device
Subito dopo aver impostato PIN o password robusta sul telefono, cerca questa app/funzione sia nel telefono che nel PC, potrebbe chiamarsi "Find Hub", "Find my", o qualcosa di simile.  
Attivala immediatamente su tutti i tuoi dispositivi.  

**RISULTATO**: nella malaugurata ipotesi di smarrimento o furto del tuo dispositivo, potrai usarne un altro (es. computer a casa, o telefono di un amico) per localizzare il tuo sulla mappa, farlo suonare (metti mai che sia sotto al cuscino del divano a 3 metri da te), ma soprattutto **per bloccarlo e per cancellare tutti i tuoi dati da remoto**, proteggendo così la cosa più preziosa che rischiavi di perdere: **la tua identità digitale** (che ovviamente vale _molto_ di più del telefono).  
Se hai attivato tutti gli opportuni backup su cloud dei dati (e lo devi fare, vedi sotto), allora hai perso solo il telefono e non foto video note documenti eccetera.



## Cifratura telefono
Verifica nelle Impostazioni del tuo telefono che sia attivata la cifratura.  
La cosa dovrebbe essere automatica con le versioni più recenti di Android e iOS.  
Questa precauzione serve a impedire la lettura delle informazioni che hai nel telefono se non si conosce un modo per sbloccarlo (PIN password impronta eccetera).



## Cifratura dischi
Se hai un PC, verifica se puoi **cifrare il disco** che contiene i tuoi dati (spesso è lo stesso disco che contiene il sistema operativo).  
Su Windows la tecnologia si chiama [Bitlocker](https://it.wikipedia.org/wiki/BitLocker).  
Lo attivi con pochi click, memorizzi la [chiave di ripristino](https://support.microsoft.com/it-it/windows/security/encryption/find-your-bitlocker-recovery-key) nel tuo password manager (fondamentale, perché quando Bitlocker si inceppa è l'unico modo che avrai per far partire il tuo PC - mi è successo più volte, applausi a Microsoft), e non ci pensi più.

**Fallo anche su tutti i dischi esterni** che usi per conservare dati.  
Non farlo sulle chiavette che usi per installare Windows/Linux su altri PC, o se le devi usare in dispositivi non-Windows.

**RISULTATO**: nessuno potrà accedere ai dati in quel disco senza conoscere la tua password dell'account Microsoft (e relativa chiave 2FA) o la chiave di recupero. Quindi se ti rubano il disco o il PC non ti possono rubare i dati.  
Tu invece non ti accorgi di nulla nell'uso quotidiano: il disco continua a funzionare esattamente come prima, con un impatto sulle prestazioni assolutamente trascurabile.



# Account

## Password manager
Oltre a proteggere i dispositivi, è necessario proteggere i propri account.  
Ne hai decine, come tutti, e ognuno deve avere una password lunga, complessa, diversa su ogni account, e modificata periodicamente. _Deve_, non "dovrebbe però amen".  

Ma:
* Non vuoi inventarti un modo per **generare** ciascuna di queste password sufficientemente complessa.  
* Non vuoi (e non puoi) **ricordare** decine di password casuali da 20 caratteri ciascuna.
* Non vuoi **mantenere** una lista delle tue password scritte in chiaro, magari stampate su un foglio di carta ogni tot tempo, che è automaticamente sempre obsoleto e quando ti serve l'hai lasciato a casa.
* Non vuoi **digitare** ogni volta password così lunghe. 

Sembra un casino! E invece no, la soluzione a tutti quanti questi problemi sta in una unica abitudine elementare e gratuita: **usare un password manager**, un programmino che ti renderà la vita **più facile** di com'era fino ad oggi, oltre che molto più sicura.  

In sequenza puoi fare così.

**STEP 1: MASTER PASSWORD**  
La prima cosa da fare è anche quella più difficile: decidere la tua **master password**, l'unica che dovrai ricordare a memoria, quella che proteggerà tutte le altre password.  
Dedicaci tutto il tempo necessario, anche qualche ora, con carta e penna o come meglio credi, documentati online per trovare qualche spunto per crearne una, poi dormici sopra e tornaci su domani a mente fresca: deve essere facile da ricordare, da digitare, lunga, e dovrai cambiarla ogni tanto per sicurezza, diciamo ogni anno per esempio - ti basta metterci l'anno dentro, per esteso in lettere è ancora meglio, "duemilaventisei".  
Una sola password da ricordare, ma con tutti i crismi.  

**STEP 2: SCEGLI IL SOFTWARE**  
Quando avrai deciso la tua master password, è il momento di **scegliere il software**.  
Ce ne sono tanti, alcuni salvano i dati in un account criptato su cloud (come [Bitwarden](https://bitwarden.com) o [1Password](https://1password.com)), altri invece in un file criptato locale (come [KeePass](https://keepass.info)), il che rende tutto più sicuro (a patto di memorizzare e backuppare questo file in modo opportuno), ma meno pratico, perché i tuoi account ti servono dappertutto, PC telefoni tablet, e sincronizzare il database a mano ogni volta che aggiungi un nuovo account o cambi una password credo sia un incubo.  
Scegli il software che preferisci tra quelli più utilizzati, crea l'account se è un password manager cloud-based, installa la app su tutti i tuoi dispositivi e, per la massima comodità, anche l'addon in tutti i browser che usi sul PC.

**STEP 3: TRASLOCA LE TUE PASSWORD**  
Se già salvavi le password nel browser, verifica se il tuo nuovo password manager ha una funzione di importazione/migrazione di queste informazioni, di solito c'è: il tuo primo obiettivo è **avere TUTTE le tue password salvate nel tuo nuovo gestore di password**, partendo da quelle vecchie.  
Una volta migrate, cancellale tutte dai browser per evitare inutile confusione.  

**STEP 4: USALO**  
Da questo momento in avanti, **quando crei un nuovo account online**, invece di _inventarti_ una password o, peggio, di _riciclarne_ una che già usavi altrove, usi semplicemente la funzione del password manager che genera una password robusta e la memorizza: e così hai risolto per sempre tutti i problemi con un paio di click, inventare + memorizzare + digitare una password solida sono già ricordi di un passato noioso.  
**Quando dovrai fare login** ti basterà cliccare il comando di compilazione automatica che il password manager ti proporrà. E così sei protetto anche da eventuali keylogger che neanche James Bond.

Perché non salvarle direttamente nel browser, senza tutto questo sbattimento?  
Perché è sempre meglio **non avere "tutte le uova nello stesso paniere"**: Google, Microsoft, Apple (a seconda di quali browser utilizzi) contengono già email contatti agenda foto video files in un singolo account, e non voglio anche tutti i miei altri account salvati lì dentro, preferisco diversificare un minimo il rischio.



## 2FA
Per proteggere i tuoi account dal furto di password, la prima contromisura è usare l'autenticazione a 2 fattori (primo fattore = la password, secondo fattore = il codicino di 6 cifre che genera la app sul tuo telefono).

Scegli la app che preferisci, da installare sul tuo telefono.  
Da fine 2026 uso [Ente Auth](https://ente.com/auth/), perché:
* consente di accedere alle tue chiavi da più dispositivi (telefono, app Windows, web)
* fa il backup automatico delle chiavi su file criptato in una cartella locale
* è open-source
* esiste [Duckey](https://github.com/aheimowitz/ente-auth-extension), l'estensione per il browser che consente di compilare automaticamente il codice nei siti web senza dover fare copia-e-incolla né usare il telefono: un click è tutto quello che serve.

Fino a fine 2026 usavo [2FAS Auth](https://2fas.com/auth), più o meno ha gli stessi pregi, tranne il fatto di esistere solamente su smartphone, il che riduce parecchio la praticità.  
La migrazione delle chiavi da 2FAS a Ente ha richiesto meno di 2 minuti al PC.

Anche per la 2FA, come per il password manager, vale il discorso "uova in panieri diversi", quindi preferisco una app dedicata invece di quelle di Google e Microsoft.

Quando hai configurato la app, **attiva l'autenticazione a 2 fattori ovunque sia possibile** (esempi: Google, Facebook, Amazon, Apple, Microsoft, Twitter, GitHub, Dropbox, LinkedIn, Instagram, Netflix, Reddit, Discord, Telegram, PayPal).  
Segui le istruzioni a schermo per creare la rispettiva chiave nel tuo telefono, sono 2 passaggi sempre uguali.  

**RISULTATO**: i dispositivi che utilizzi normalmente restano loggati senza chiederti ogni volta di rifare il login, quindi anche il disagio di dover inserire il secondo fattore è in realtà davvero molto basso perché non succede quasi mai.  
Ma la protezione degli account con 2FA è enormemente più robusta, perché se rubano la tua password non riescono ad entrare senza il codice giusto, e quello ce l'hai solo tu nel tuo telefono.



## Codici di recupero
Tutti i servizi dove attivi la 2FA ti forniscono dei codici di recupero **monouso**, da usare solo nel caso critico in cui tu non possa più effettuare l'autenticazione standard con password + 2FA (per esempio se non hai accesso al tuo telefono che genera i codici per la 2FA).  
**Devi salvare questi codici da qualche parte**, per esempio nelle note del tuo password manager così sai sempre dove trovarli.  
Ovviamente il codice di recupero dello stesso password manager dovrà stare da un'altra parte, per non chiuderti fuori dal tuo stesso fortino. Stampalo su carta magari.



## Passkeys
Ovunque sia possibile (esempi: Google, Microsoft, Apple, Amazon, PayPal, Facebook, X, Linkedin, GitHub, TikTok, eBay, Discord, Dropbox, Adobe, Nintendo, ...) attiva anche l'accesso tramite [**passkey**](https://www.passkeys.com/it/cose-una-passkey).  
Va fatto separatamente su ciascun dispositivo che usi, ma alcuni password manager (ad esempio Bitwarden) consentono di memorizzare al proprio interno anche le passkeys, così ti basta crearne una ed è subito condivisa su tutti i tuoi dispositivi dove hai installato Bitwarden.  
Questa modalità di accesso è ancora più comoda (letteralmente UN CLICK per fare login!) e più sicura rispetto alla combinazione "password robusta + 2FA", perché una passkey non si può rubare dai database, ma occhio a non perdere tutte le passkey di un determinato account sennò non entri più (spoiler: non può succederti se seguirai le indicazioni più sotto per backuppare tutto come si deve).

Esistono anche dispositivi hardware che memorizzano passkeys al proprio interno, come le Yubikey, ma per ora preferisco ancora la praticità di Bitwarden. Potrei valutare eventualmente di memorizzare l'accesso al solo Bitwarden in una Yubikey da tenere in casa, ma non sono molto convinto che lo sforzo giustifichi la grande scomodità aggiuntiva.



## Cambio password annuale
Promemoria per il 2 gennaio "Cambio password", ripetuto ogni anno.  
Dentro alle note del promemoria ci scrivo l'elenco dei servizi principali, quelli che se mi rubassero l'account sarebbe un problema per i dati o per la reputazione: account Google, account Microsoft, email, banca, spid, social, e poco altro.  
Con il prezioso supporto del password manager, **ogni anno cambio tutte queste password**: le genero e le salvo con due click, non devo inventare né ricordare nulla.  
E' una rottura di scatole, certo, ma facendo tutto al PC in 15-30 minuti all'anno la questione è chiusa, tanto sono in ferie il 2 gennaio.



# Backup

## Google Foto
Attiva il **backup automatico di tutte le foto e i video che fai** con lo smartphone.  
Escludi magari il backup delle foto che arrivano da Whatsapp e Telegram se hai il piano base gratuito, perché foto e soprattutto video occupano spazio velocemente.  

Se fai tante foto da aver bisogno di più spazio significa che fare foto è importante per te, quindi ha automaticamente senso pagare quei 3 euro al mese per estendere lo spazio disponibile e non pensarci più.  
I piani ancora più costosi hanno davvero _tanto_ spazio, quindi una soluzione c'è sempre ad un prezzo ragionevole e senza sbattimenti.  



## Google Drive
Invece di sparpagliarli tra Desktop e cartelle improbabili, abìtuati a **salvare tutti i tuoi file in Google Drive** o analogo servizio di cloud storage, es. Microsoft OneDrive se usi Windows - l'importante è che sia trasparente, aggiornato in realtime, e consultabile in lettura e scrittura da tutti i tuoi dispositivi.  

A parte l'ovvia praticità di poter accedere ai tuoi file ovunque (che mi è servita decine di volte, dal medico, in banca, ovunque servisse recuperare un documento o una informazione che avevo già archiviato), è anche una prima forma di "quasi-backup" nei soliti casi di danneggiamento/smarrimento/furto di uno dei tuoi dispositivi.

Se lo spazio del tuo cloud storage sta per esaurirsi, di solito non vale la pena perdere tempo a ri-organizzare i file per recuperare qualche centinaio di MB sacrificando la copia online di qualcosa: costa molto meno pagare per estendere lo storage su cloud, [con Google si parte da circa 3 euro al mese](https://one.google.com/about/plans) per esempio, e così mantieni la stessa organizzazione dei tuoi dati e non sacrifichi nulla. Nessuno dei tuoi dati vale meno di 3 euro al mese.



## Backup locale
Sapevi che prima o poi ci sarebbe stato un paragrafo dedicato alla pratica meno adottata da tutti i "casual users" della tecnologia vero?  
Eccolo qua: **devi fare il backup dei tuoi dati**, non ci sono scuse.  
Intendo, _se_ hai dei dati ovviamente. Nel mio caso ho l'intera vita archiviata nel PC, quindi il backup non si discute.

Non basta Google Drive o simile, quello non è un vero backup rigoroso, ti serve un sistema che salva tutti i tuoi file:
* in un posto **diverso**, perché 2 backup salvati nello stesso posto si rovinano/perdono contemporaneamente
* in un posto che sia facilmente **raggiungibile**, perché quando ne avrai bisogno non dovrai avere ostacoli
* **versionandoli**, perché se ti becchi un ransomware e il nuovo backup sovrascrive quello precedente hai perso tutto
* **facilmente/automaticamente**, perché è già una scocciatura di suo, ci manca solo che sia pure faticoso
* **criptandoli**, perché se ti rubano il backup almeno non riescono ad accedere ai dati
* possibilmente **deduplicando** i dati, cioè riconoscendo automaticamente tra i vari file e le varie versioni di essi tutti i blocchi di byte in comune per occupare meno spazio sul supporto (questo è importante se il costo del backup dipende dallo spazio che occupa)

Io per questo scopo ho scelto [restic](https://restic.net/), un tool opensource a linea di comando che ha tutte le caratteristiche che ho elencato, e salvo questi miei backup in un disco USB che a sua volta è criptato con Bitlocker.

Se preferisci la facilità d'uso, rinunciando a versionamento e deduplica, almeno un copia-e-incolla dei tuoi file in un disco USB criptato è il minimo sindacale, da pianificare ad esempio mensilmente.

In passato ho usato un servizio in abbonamento di backup su cloud, [Backblaze](https://www.backblaze.com/cloud-storage/solutions/backup-and-archive) (ma ce ne sono tanti altri).  
Il pregio principale era il vero _set-and-forget_: praticamente lo ho solamente installato e non ci ho più pensato, e Backblaze ha caricato online la copia di TUTTI i file del disco.  
Il backup iniziale dura alcuni giorni, ma con una connessione ad internet a tariffazione flat la cosa è trasparente, nemmeno te ne accorgi.  
Dopodiché tutto si sincronizza in tempo reale versionando tutti i file, come accade con Google Drive.  
Se non vuoi sbattimenti, questo tipo di servizi di backup su cloud sono ottimi secondo me.



# Profilazione

## YouTube senza pubblicità
YouTube esagera con le pubblicità.  
Se sei d'accordo, ecco 2 soluzioni per guardare i video su YouTube senza interruzioni pubblicitarie.

Su **PC, smartphone e tablet** basta **usare [Brave](https://brave.com) per accedere a YouTube**.  
Tutto qua, facile facile.  
Incidentalmente, Brave è apprezzato per la tutela di altri aspetti della privacy online, potresti usarlo come unico browser e non sbaglieresti.

Su **Android TV / Google TV**, puoi installare l'eccellente app [SmartTube](https://smarttubeapp.github.io/), che trovo addirittura più pratica della app originale YouTube, e che integra [SponsorBlock](https://sponsor.ajay.app/), quindi automaticamente rimuove le pubblicità innestate dalla piattaforma e anche buona parte delle promozioni che fanno tanti content creator: il player che ho sempre sognato, probabilmente lo userei anche se pagassi l'abbonamento a YT Premium, perché il salto automatico delle sponsorizzazioni "raccontate" è proprio una gran bella cosa.

C'è anche [OpenTubeX](https://opentubex.org), una app multipiattaforma fantastica, che gira ovunque, ancora più orientata alla privacy perché funziona senza fare login al tuo account YT e integra [SponsorBlock](https://sponsor.ajay.app/) (per saltare segmenti sponsorizzati, intro e altre parti fastidiose dei video), [DeArrow](https://dearrow.ajay.app/) (per sostituire titoli e miniature clickbait), [Return YouTube Dislike](https://returnyoutubedislike.com/) (per visualizzare il n° di dislike, normalmente nascosto da YT), [AiSList](https://aisloplist.com/) (per nascondere i 90k+ canali che pubblicano AI slop).



## YouTube Music senza pubblicità
[ytm-rs](https://grapedjuice.github.io/ytm-rs) è un player YouTube Music opensource per desktop (Windows Mac Linux), che rispetto alla webapp o alla pagina aperta nel browser su YTMusic ha questi vantaggi:
* **Niente pubblicità**.
* **Integrazioni**: importazione da Spotify, scrobbling su Last.fm e ListenBrainz, Discord Rich Presence.
* **Audio più curato**: equalizzatore, normalizzazione, playback gapless e crossfade.
* **Download**: puoi salvare i brani in `.m4a` o `.opus` completi di tag, copertina e testi integrati.
* **Testi karaoke avanzati:** Sincronizzazione parola per parola da più sorgenti, traduzioni e salto rapido cliccando sulle righe.
* **Leggerezza/reattività** maggiori rispetto anche alla semplice pagina web di YTMusic aperta nel browser.



## Altri strati
Non è solo YouTube che esagera con le pubblicità.  
Mi sono dotato anche di:
* [**uBlock Origin Lite**](https://chromewebstore.google.com/detail/ublock-origin-lite/ddkjiahejlhfcafbddmgiahcphecmpfh?hl=it&pli=1), estensione per i browser che blocca pubblicità e tracker su qualunque sito; chiaramente l'intervento è limitato al browser in uso.
* [**Portmaster**](https://safing.io), software che blocca pubblicità, tracker, telemetria e domini malevoli a livello di sistema operativo: in questo caso l'intervento abbraccia tutti i software nel PC, non solo il browser.
* [**Pi-hole**](https://pi-hole.net) installato in un mini-PC che uso come DNS per l'intera rete domestica, bloccando pubblicità, tracker e telemetria su qualunque dispositivo connesso al mio router, senza bisogno di configurare né installare nulla sui dispositivi stessi. Il consumo del mini-PC online 24/7 è irrisorio, pochi euro all'anno, grazie all'hardware orientato all'efficienza energetica, e al sistema operativo installato ([Linux Debian](https://www.debian.org) 13) che è molto parco specie nell'uso "server" senza interfaccia grafica.

Questi attori hanno ampie sovrapposizioni su quello che bloccano, e non credo sia necessario adottarli per forza tutti e tre.



# Pagamenti

## Offline, pago con lo smartphone
Per pagare nei negozi (e ultimamente anche online) **uso sempre Google Pay** sul telefono invece della card di plastica.  
Questo perché ad ogni pagamento Google Pay presenta al POS un numero di card virtuale invece di quello reale, quindi anche eventuali [skimming](https://it.wikipedia.org/wiki/Skimmer) non prenderebbero i dati della mia card reale.  

Oltre a questo, c'è ovviamente la comodità di non dover mai digitare il PIN (sostituito dall'impronta digitale sul telefono, molto più rapida e sicura), e di ritrovare tutte le transazioni registrate subito anche in Google Pay senza dover attendere che siano registrate nell'homebanking (mi è tornato utile più volte durante le ferie).



## Online, pago con PayPal o Google Pay
Negli ecommerce **pago con PayPal o Google Pay** invece che con la carta di debito/credito.  
Anche in questo caso, il motivo principale è avere uno strato aggiuntivo in mezzo tra la mia carta e il negozio, così da non far circolare i dati della mia carta di pagamento. PayPal offre anche alcune tutele aggiuntive per gli acquirenti, ed è comodo per lo scambio di denaro con altri utenti (un po' come si può fare con SatisPay).



# Identità digitale
Attiva lo SPID per i rari casi in cui è ancora l'unico modo di accedere online ad un servizio (per esempio il fondo pensione FonTe).  

Per una soluzione molto più pratica e "future-proof" (dato che lo SPID potrebbe essere abolito), usa [CieID](https://www.cartaidentita.interno.gov.it/info-utili/cie-id-2/): devi avere la CIE e un telefono con NFC, e seguire la procedura nella app per attivare l'autenticazione su tutti e 3 i livelli proposti. Nulla di particolarmente complicato, solo un po' lunghetto.

**RISULTATO**: l'autenticazione nei siti istituzionali diventa elementare, più facile del classico login+password, perché ti basta un tocco sul telefono per riconoscere l'impronta e sei dentro.  
CieID è sostanzialmente la copia digitale della tua CIE fisica, accessibile sul tuo telefono e sbloccabile con la tua impronta: quindi come prerequisito c'è il fatto di mettere in sicurezza il tuo smartphone, come descritto più sopra.



# Copia digitale dei documenti
Una volta sistemata CieID, installa e attiva la app [IO](https://ioapp.it), che è comodissima per le interazioni con le istituzioni pubbliche.  
Nella stessa app, attiva la funzione [IT-Wallet](https://innovazione.gov.it/progetti/sistema-it-wallet) per tutti i documenti che ti riguardano (es. patente di guida, certificato di residenza, certificato di laurea).

**RISULTATO**: questa copia digitale dei documenti servirà nei casi in cui la relativa copia fisica venga smarrita, rubata, o dimenticata a casa - esempio: portafoglio a casa, e polizia stradale che ti chiede la patente.



# ICE kit (compreso backup password + chiavi 2FA)
ICE = In Caso di Emergenza.  
È il momento delle domande brutte che non ti eri ancora fatto.  
**Che succede se muori o se ti capita qualcosa** che compromette le tue facoltà di accedere o di comunicare i tuoi dati? Magari sei tu a gestire banca, utenze, contratti, e tante altre cose di famiglia... Come farà chi vive con te ad accedere senza impazzire?  

Per fronteggiare questa eventualità, ho preparato un "kit di emergenza", composto di: 
1. archivio cifrato, un singolo file consegnato ai miei familiari, che contiene:
  * backup del database del password manager
  * backup delle mie chiavi 2FA
  * elenco di tutti gli asset (conti correnti, investimenti, assicurazioni, eccetera)
2. foglio di carta con le istruzioni per accedere all'archivio cifrato. Questo foglio è allegato al mio testamento. Senza questo foglio è impossibile accedere all'archivio cifrato.  

Ogni anno, subito dopo aver aggiornato tutte le mie password, dedico ulteriori 2 minuti a creare la versione aggiornata del mio ICE Kit, e consegno il nuovo archivio cifrato ai familiari alla prima occasione.   
Una copia è per me stesso, su supporto fisico, che non si sa mai.  
Un mazzetto di chiavi USB lowcost da 1GB o anche più piccole (sostanzialmente scarti di magazzino) costa pochissimo, se vuoi distribuire il tuo ICE Kit su supporto fisico.

E così implicitamente ho anche già fatto una cosa fondamentale: il **backup di tutti i miei account e di tutte le mie chiavi 2FA**, aggiornato proprio dopo il cambio password annuale. Questo è fondamentale, perché anche se perdessi l'accesso al mio password manager e/o alle mie chiavi 2FA, potrei in pochi minuti ripristinare entrambi su qualsiasi altro dispositivo.



# Conclusioni
La sicurezza digitale non è roba da hacker in felpa nera o da paranoici seriali.  
Spero di averti dato qualche spunto di riflessione, alla fine **sono i nostri dati** e non c'è nessuno che li protegge per noi: dobbiamo arrangiarci, ma per fortuna gli strumenti ci sono tutti e anche gli strumenti gratuiti vanno benissimo.
