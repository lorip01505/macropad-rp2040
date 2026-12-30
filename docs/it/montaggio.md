# Montaggio e prima accensione

> [!WARNING]
> Il saldatore scotta e una saldatura sbagliata può rovinare la scheda o il computer. Lo fai **a tuo rischio**.
> Nessuna garanzia, nessuna responsabilità: [avviso](../../README.it.md#avviso).

Tempo: circa un'ora e mezza. Difficoltà: facile, con 15 saldature su fori grandi.

## Cosa serve

**Arriva da JLCPCB:** la scheda con tutti i componenti piccoli già montati.

**Da comprare:**

| Quantità | Pezzo | Note |
|---:|---|---|
| 6 | switch meccanici tipo MX | qualunque marca, a 3 o 5 piedini. Non si saldano: si infilano |
| 6 | tasti 1u per switch MX | qualunque profilo |
| 1 | encoder EC11 con pulsante | albero a D lungo **15 mm**, 20 scatti |
| 1 | display **Waveshare 1.47inch LCD Module** (codice 22224) | con il suo cavetto a 8 fili |
| 4 | inserti a caldo M3, lunghi **4 mm**, diametro esterno 4,6 mm circa | per i fori da 4,0 mm del case |
| 2 | viti M3 × 10 a testa **svasata** (ISO 10642) | davanti |
| 2 | viti M3 × 16 a testa **svasata** (ISO 10642) | dietro |
| 4 | viti M2 × 8 | per il display |
| 4 | piedini di gomma adesivi da 8 mm | |
| 1 | cavo USB-C **dati** | molti cavi economici portano solo la corrente |

**Attrezzi:** saldatore, stagno, tronchesine, cacciavite, e se possibile un multimetro.

**Da stampare:** i 5 pezzi del case, vedi [stampare il case](stampa.md).

## 1. Controllo prima di collegare qualunque cosa

Sul lato componenti ci sono tre piazzole rotonde con il nome: `5V`, `GND`, `3V3`.

Metti il multimetro su **continuità** (il simbolo che suona) e tocca:

| Da | A | Deve |
|---|---|---|
| `GND` | `5V` | **non** suonare |
| `GND` | `3V3` | **non** suonare |
| `5V` | `3V3` | **non** suonare |

Un breve *bip* all'inizio è normale: sono i condensatori che si caricano. Se il suono è continuo, **non collegare la scheda** e guarda se c'è dello stagno tra due piedini.

Ripeti questo controllo dopo ogni saldatura: è la tua vera assicurazione.

## 2. Prima accensione, scheda nuda

1. Collega la scheda al computer. Meglio una porta USB del PC o un hub, non un caricatore potente.
2. Si accende il **LED verde**.
3. Multimetro in **volt continui (DC)**, puntale nero su `GND`:

| Piazzola | Valore giusto |
|---|---|
| `5V` | da 4,6 a 5,2 V |
| `3V3` | da 3,2 a 3,4 V |

4. Tocca il processore e il regolatore: devono restare **appena tiepidi**.

**Se il LED non si accende, un valore è sbagliato o qualcosa scotta: stacca subito il cavo.** Un fusibile che si ripristina da solo protegge scheda e computer, ma lasciare un guasto sotto tensione non aiuta. Aspetta un minuto e ricontrolla il punto 1.

## 3. Il programma

Conviene metterlo adesso, mentre la scheda è comoda da maneggiare: segui [firmware](firmware.md), poi torna qui.

## 4. Saldare l'encoder

L'encoder va sul lato **senza componenti**.

1. Infila i piedini e spingilo finché appoggia piano.
2. Gira la scheda, salda **un solo piedino**, controlla che sia dritto, poi salda gli altri.
3. Salda anche le due linguette grandi ai lati: sono quelle che reggono la manopola.

## 5. Collegare il display

1. Taglia il cavetto del display a circa **7 cm** dal connettore bianco e spela 3 mm di ogni filo.
2. Appoggia il distanziale stampato sulla scheda, poi il display con lo schermo verso l'alto e il connettore verso la presa USB.
3. Fissalo da sotto con le 4 viti M2 × 8. Stringi con due dita: basta che non balli.
4. Infila il connettore e salda i fili nei fori con i nomi, **uno per uno, leggendo le scritte**:

| Foro | `VCC` | `GND` | `DIN` | `CLK` | `CS` | `DC` | `RST` | `BL` |
|---|---|---|---|---|---|---|---|---|

I nomi sono gli stessi stampati sul display. I colori dei fili cambiano da un lotto all'altro: fidati dei nomi.

5. Rifai il controllo del punto 1, poi collega il cavo USB: il display deve accendersi.

## 6. Gli inserti

Con il saldatore a 220 °C (PLA) o 250 °C (PETG), appoggia ogni inserto sul suo foro e lascialo scendere **senza spingere forte**, finché è a filo.

- 2 nel guscio, negli angoli posteriori
- 2 nella piastra dei tasti, da sotto

## 7. Chiudere

1. Infila la piastra dei tasti nel guscio **dall'alto**: si ferma da sola sul bordo inclinato.
2. Gira il guscio a testa in giù e appoggia la scheda, con la presa USB nella sua finestra.
3. Metti sopra la base traslucida.
4. Avvita: le due viti **corte davanti**, le due **lunghe dietro**. Ferma appena senti resistenza.
5. Attacca i quattro piedini.
6. Gira tutto, infila gli switch premendo dritto finché fanno *clic*, poi i tasti e la manopola.

> Infila gli switch con i due piedini metallici verso la parte **posteriore** e controlla che siano dritti: se uno si piega, raddrizzalo con una pinzetta.

## Se qualcosa non va

| Problema | Cosa guardare |
|---|---|
| Il computer non vede niente | il cavo: provane uno che sicuramente passa i dati |
| Un tasto non risponde | togli lo switch e guarda se un piedino si è piegato |
| Display nero ma LED accesi | i fili `VCC`, `GND` e `BL`, poi gli altri |
| Immagine capovolta | in `config.py` metti `SCREEN_UPSIDE_DOWN = True` |
| La manopola va al contrario | in `config.py` metti `KNOB_REVERSED = True` |
| Servono due scatti per un passo | in `config.py` metti `KNOB_STEPS = 2` |
| Vuoi ricominciare da capo | tieni premuto `BOOT` da sotto con una graffetta e collega il cavo |
