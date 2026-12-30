<div align="center">

# Macropad RP2040

**Sei tasti, una manopola, un display a colori e la luce sotto la base. Progettato partendo dal solo chip.**

![Macropad RP2040](docs/images/macropad.gif)

[Read in English](README.md) · [Video](docs/images/macropad.mp4) · [Ordinare la scheda](docs/it/ordine.md) · [Stampare il case](docs/it/stampa.md) · [Montaggio](docs/it/montaggio.md) · [Programma](docs/it/firmware.md)

</div>

> **Stato: pronto da ordinare, non ancora costruito.** La scheda supera tutti i controlli elettrici e di disegno, l'alimentazione è
> simulata, il case è verificato sul modello 3D della scheda e il programma gira su un macropad simulato. Nessuno però ne ha ancora
> saldato uno: se sei il primo, [racconta com'è andata](../../issues/new/choose).

> [!WARNING]
> **Lo costruisci e lo usi a tuo rischio.** Nessuna garanzia e nessuna responsabilità: leggi prima l'[avviso](#avviso).

## Cosa fa

- **Sei tasti meccanici** con prese hot-swap: gli switch si cambiano senza saldare.
- **Una manopola** per zoom, volume o scorrimento. Premila per cambiare profilo, tienila premuta per regolare la luce.
- **Un display a colori da 1,47"** che mostra cosa fa ogni tasto in quel momento.
- **La luce sotto la base**, che prende il colore del profilo e risponde a tasti e manopola.
- **Un solo file di testo** per cambiare tutto. Nessun programma da installare, nessun driver.
- **Una porta Qwiic** sul lato per sensori e altri moduli.

Sono già pronti i profili per SOLIDWORKS, Siemens NX, multimedia e VS Code.

![Cosa mostra il display](docs/images/display-it.png)

## Dentro

![Vista esplosa](docs/images/exploded-it.jpg)

| | |
|---|---|
| Misure | 67 × 75 mm, alto da 18 a 27 mm, inclinato di 7° |
| Processore | RP2040, due core a 125 MHz, 16 MB di memoria |
| Scheda | 62 × 70,5 mm, 2 strati, componenti montati a macchina su un solo lato |
| Display | Waveshare 1,47", 320 × 172 pixel, IPS |
| Tasti | 6 tipo MX, passo 19,05 mm, hot-swap |
| Luce | 6 LED RGB dietro una base traslucida |
| Collegamento | USB-C |
| Case | 5 pezzi stampati, senza supporti, 4 viti |

| Lato componenti | Lato superiore |
|---|---|
| ![Lato componenti](docs/images/pcb-bottom.png) | ![Lato superiore](docs/images/pcb-top.png) |

## Costruirne uno

1. **[Ordina la scheda](docs/it/ordine.md)** su JLCPCB: circa 53 $ più spedizione e tasse per cinque schede, due già montate.
2. **[Stampa il case](docs/it/stampa.md)**: cinque pezzi, 40 g di plastica, meno di due ore con una stampante veloce.
3. **[Montalo](docs/it/montaggio.md)**: 15 saldature facili e quattro viti, con i controlli da fare prima di accendere.
4. **[Carica il programma](docs/it/firmware.md)** e scegli i tuoi tasti.

Oltre alla scheda servono switch, tasti, encoder, display e qualche vite: circa 30 €, elencati nella guida al montaggio.

## Si può collegare senza paura?

È stata la prima domanda di questa versione. Tra il computer e la scheda ci sono un fusibile che si ripristina da solo, un limitatore
di picchi e la protezione dalle scariche elettrostatiche. I casi peggiori sono stati simulati:

| Cosa succede | Risultato |
|---|---|
| Colleghi il cavo a una porta già accesa | al massimo 5,2 V con un cavo normale; i componenti ne accettano 5,5 |
| Cortocircuito sui 5 V | il fusibile si apre e lascia passare 0,15 A |
| Cortocircuito sui 3,3 V | il regolatore limita la corrente e si scalda: stacca il cavo |

Le simulazioni non sono misure e **non sono una garanzia**: [circuiti, grafici e limiti](hardware/simulation/README.md).

## Cosa c'è nelle cartelle

| Cartella | Contenuto |
|---|---|
| [`hardware`](hardware) | progetto KiCad, impronte, modelli 3D, simulazioni |
| [`production`](production) | file da caricare su JLCPCB e il programma che li crea |
| [`enclosure`](enclosure) | parti SOLIDWORKS, STEP e file da stampare |
| [`firmware`](firmware) | cosa copiare sul macropad, esempi, prove |
| [`docs`](docs) | guide, e [come è fatto](docs/design.md) |

La versione 1.1 resta nella storia, con l'etichetta `v1.1`: [ecco cosa è cambiato](CHANGELOG.md).

## Avviso

Questo è un progetto amatoriale, condiviso gratis, **così com'è e senza alcuna garanzia**. Nessuno ha ancora costruito la versione 2.

Ordinarlo, costruirlo e usarlo è una tua scelta e **una tua responsabilità**. Nei limiti consentiti dalla legge, Lorenzo Pirini e chi
ha contribuito **non rispondono** di danni, infortuni, perdite o spese che derivano dai file, dalle guide o da un macropad costruito
con essi: un computer danneggiato, una scottatura, un ordine sbagliato, una scheda difettosa o qualsiasi altra cosa.

Non è un prodotto certificato: non ha la marcatura CE. Controlli e simulazioni non garantiscono che sia sicuro. Se non sei sicuro di
quello che fai, chiedi a qualcuno che lo sa. Il testo completo è nella [LICENSE](LICENSE).

## Licenza

Programma e script: [MIT](LICENSE). Scheda, case e documentazione: [CC BY-NC-SA 4.0](LICENSE). Puoi costruirlo, modificarlo e
condividerlo; per venderlo devi chiedere.
