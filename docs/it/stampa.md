# Stampare il case

> [!WARNING]
> Lo usi **a tuo rischio**. Nessuna garanzia, nessuna responsabilità: [avviso](../../README.it.md#avviso).

Cinque pezzi, **senza supporti**, circa 40 g di plastica. Quattro viti da sotto tengono insieme tutto.

![I cinque pezzi e quello che contengono](../images/exploded-it.jpg)

| Pezzo | File | Materiale | Lato sul piatto |
|---|---|---|---|
| Guscio | [`shell.stl`](../../enclosure/print/shell.stl) | PLA o PETG, il colore che vuoi | la faccia visibile |
| Piastra dei tasti | [`switch-plate.stl`](../../enclosure/print/switch-plate.stl) | come il guscio | la faccia visibile |
| Manopola | [`knob.stl`](../../enclosure/print/knob.stl) | il colore che vuoi. Il segno sopra è un incavo: una goccia di vernice lo fa risaltare | la faccia visibile |
| Distanziale del display | [`display-spacer.stl`](../../enclosure/print/display-spacer.stl) | qualsiasi | uno qualunque |
| Base | [`base.stl`](../../enclosure/print/base.stl) | PETG o PLA **traslucido**: la luce esce da qui | il lato con i piedini |

I file sono **già girati nel verso giusto**.

## Stampa

**Con una Bambu Lab P2S** apri [`macropad-p2s.3mf`](../../enclosure/print/macropad-p2s.3mf): due piatti pronti. Imposta i filamenti che hai e
stampa. Bambu Studio stima **56 minuti** per i pezzi scuri e **45 minuti** per la base.

Con un'altra stampante:

| Voce | Valore |
|---|---|
| Altezza strato | 0,2 mm, ugello da 0,4 mm |
| Pareti | 3 |
| Riempimento | 15 % |
| Supporti | nessuno |
| Piatto | uno ruvido dà una bella finitura alle facce visibili |

I fori per i quattro inserti sono larghi 4,0 mm, per inserti lunghi 4 mm e larghi circa 4,6 mm. Se i tuoi sono diversi, cambia il foro in
`MP_Shell.SLDPRT` e `MP_SwitchPlate.SLDPRT`: è una sola quota per ciascuno.

## Misure

| | |
|---|---|
| Case | 67,4 × 75,2 mm, alto 18 mm davanti e 27 mm dietro |
| Inclinazione | 7° |
| Spazio attorno alla scheda | 0,35 mm per lato |
| Fori degli switch | 14,05 mm |
| Manopola | larga 19,2 mm, per albero a D da 6 mm |

I file originali SOLIDWORKS sono in [`enclosure/solidworks`](../../enclosure/solidworks), quelli per gli altri programmi in
[`enclosure/step`](../../enclosure/step).
