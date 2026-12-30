# Ordinare la scheda su JLCPCB

> [!WARNING]
> Ordini **a tuo rischio**. Prima di pagare controlla tu i file, i componenti e il prezzo.
> Nessuna garanzia, nessuna responsabilità: [avviso](../../README.it.md#avviso).

Servono circa 15 minuti. Il risultato: **5 schede, 2 delle quali già montate** (è il minimo che JLCPCB accetta).

**Costo indicativo: 53 $ più spedizione e tasse**, con i prezzi del 30 dicembre 2026: [ecco cosa paghi](#5-pagare).
Il prezzo vero è quello che vedi nel carrello.

## I tre file da caricare

| File | A cosa serve |
|---|---|
| [`macropad-rp2040-v2.0-gerbers.zip`](../../production/macropad-rp2040-v2.0-gerbers.zip) | il disegno del circuito |
| [`macropad-rp2040-v2.0-bom.csv`](../../production/macropad-rp2040-v2.0-bom.csv) | l'elenco dei componenti |
| [`macropad-rp2040-v2.0-cpl.csv`](../../production/macropad-rp2040-v2.0-cpl.csv) | dove va ogni componente |

Non aprire e non salvare i due `.csv` con Excel: può cambiare i numeri. Caricali così come sono.

## 1. La scheda

Vai su [cart.jlcpcb.com/quote](https://cart.jlcpcb.com/quote) e carica il file `.zip`. Il sito legge da solo le misure: **62 × 70,5 mm, 2 strati**.

Lascia tutto com'è, tranne:

| Voce | Scegli |
|---|---|
| PCB Qty | **5** |
| PCB Color | **Green** (gli altri colori costano di più o ritardano) |
| Surface Finish | **HASL (with lead)**; *LeadFree HASL* se vuoi evitare il piombo |
| PCB Thickness | **1.6 mm**: il case è disegnato su questo spessore |
| Mark on PCB / Order Number | **Specify a location** (sulla scheda c'è già la scritta `JLCJLCJLCJLC`) |

## 2. Il montaggio

Più in basso attiva **PCB Assembly**.

| Voce | Scegli |
|---|---|
| PCBA Type | **Economic** |
| Assembly Side | **Assemble bottom side**: tutti i componenti stanno sotto |
| PCBA Qty | **2** |
| Tooling holes | **Added by Customer**: i fori ci sono già |
| **Confirm Parts Placement** | **Yes**: JLCPCB ti mostra la scheda e aspetta il tuo ok prima di montarla. Costa pochissimo e vale molto |

Premi **Next**, poi carica il `bom.csv` e il `cpl.csv`.

## 3. I componenti

Compare l'elenco: devono essere tutti trovati. Due cose normali:

- l'**encoder** e il **display** non ci sono, perché li saldi tu (vedi [montaggio](montaggio.md));
- alcuni pezzi sono *Extended*: hanno un piccolo costo fisso, già contato nel prezzo sopra.

Se un pezzo è **esaurito**, non sostituirlo a caso: la tabella in fondo dice cosa puoi cambiare.

## 4. Il controllo che conta

Nella pagina seguente vedi la scheda **dal lato di sotto** con i componenti disegnati sopra. Confrontala con questa immagine:

![Cosa controllare](../images/pcb-check.png)

Questi pezzi hanno un verso, e sulla scheda c'è un segno bianco per ognuno:

| | Sigla | Cos'è | Come deve stare |
|---|---|---|---|
| **A** | C1, C3, C4 | condensatori gialli al tantalio | la **striscia** vicino al **+**. È il controllo più importante: montati al contrario si scaldano |
| **B** | D1, D9, D2 | diodi e LED verde | la **riga** dal lato chiuso della cornice bianca |
| **C** | U1, U3, U4 | protezione USB, processore, memoria | il **pallino** vicino al triangolino bianco |
| **D** | D3 … D8 | LED colorati | l'**angolo tagliato** vicino alla `L` bianca |
| | U2, J1, J3 | regolatore, USB-C, Qwiic | i piedini sulle loro piazzole, le aperture verso il bordo |

Ho confrontato ogni componente con il suo disegno ufficiale JLCEDA/EasyEDA, quindi ci si aspetta di trovarli giusti. Però è JLCPCB a montarli: **se qualcosa è girato, correggilo** con le frecce di rotazione, oppure scrivilo nelle note.

## 5. Pagare

| Cosa | $ |
|---|---:|
| 5 schede nude | 4 |
| Preparazione della macchina e maschera per lo stagno | 10 |
| 7 tipi di componenti *Extended*, circa 3 l'uno | 21 |
| Tutti i componenti per due schede | 17 |
| Saldatura e controllo del montaggio | 1 |
| **Totale** | **53** |

I componenti *Extended* non sono già sulla macchina: qualcuno deve caricare a mano ogni tipo. Qui sono l'RP2040, il quarzo, la presa USB, i LED
colorati, le prese dei tasti, il fusibile e la presa Qwiic. JLCPCB può aggiungere circa 4 $ se le linguette della presa USB vengono saldate a mano.

- **La maggior parte del costo è fissa.** Farsi montare tutte e cinque le schede invece di due aggiunge solo 16 $ circa.
- **Per spendere meno** togli la spunta a **J3** nell'elenco dei componenti: circa 4 $ in meno, e rinunci solo alla porta Qwiic.
- **Per non spendere di più** resta su *Economic*, verde e due strati. Il solo montaggio *Standard* aggiunge circa 40 $.

La spedizione più economica va bene. Si aggiungono l'IVA e, dal 2026, un dazio di 3 € e una tassa di 2 € per ogni tipo di merce nel pacco: li
paghi nel carrello o al corriere. In Italia, tutto compreso, conta circa 75-80 €. Tempi tipici: circa una settimana di produzione più la spedizione.

## Se manca un componente

| Sigla | Puoi mettere |
|---|---|
| resistenze e condensatori piccoli | un altro con **stesso valore, stessa misura e tensione uguale o più alta** |
| C1, C3, C4 | tantalio 10 µF, almeno 16 V, misura A (3216), ESR tra 1 e 4 Ω. **Non** ceramico: serve proprio quella resistenza interna |
| SW1 … SW6 | prese *Kailh CPG151101S11* di qualunque colore |
| U4 | W25Q128 oppure W25Q64, in contenitore SOIC-8 largo (208 mil) |
| D3 … D8, U1, U3, Y1, J1 | niente sostituzioni: aspetta che tornino disponibili |

## Rifare i file

Se modifichi la scheda in KiCad, questo comando controlla tutto e riscrive i tre file:

```
python production/make_files.py
```
