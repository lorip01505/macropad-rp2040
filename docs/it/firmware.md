# Il programma

> [!WARNING]
> Lo usi **a tuo rischio**. Nessuna garanzia, nessuna responsabilità: [avviso](../../README.it.md#avviso).

Il macropad si presenta al computer come una tastiera, quindi non servono driver. I tasti si cambiano scrivendo in un file di testo.

## Installarlo la prima volta

1. Scarica **CircuitPython 11.0.1 per Raspberry Pi Pico** da
   [circuitpython.org/board/raspberry_pi_pico](https://circuitpython.org/board/raspberry_pi_pico/): è un file `.uf2`.
2. **Tieni premuto il pulsante `BOOT`** della scheda e collega il cavo USB. Compare una chiavetta chiamata `RPI-RP2`.
3. Trascina il file `.uf2` nella chiavetta. Dopo qualche secondo sparisce e ne compare un'altra, `CIRCUITPY`.
4. Copia **tutto il contenuto** della cartella [`firmware/CIRCUITPY`](../../firmware/CIRCUITPY) nella chiavetta, sostituendo i file già presenti.
5. Stacca e ricollega il cavo. Fatto.

## Usarlo

| Azione | Effetto |
|---|---|
| Premi un tasto | esegue la scorciatoia scritta sul display |
| Gira la manopola | zoom, volume o scorrimento, secondo il profilo |
| Premi la manopola | passa al profilo seguente |
| Tieni premuta la manopola e poi girala | regola la luce della base |

Il pallino in alto a destra è colorato quando il computer è collegato. Dopo 10 minuti senza uso display e luci si spengono: il primo tasto li riaccende e funziona subito.

## Cambiare i tasti

Apri `config.py` nella chiavetta `CIRCUITPY` con il Blocco note, modifica e **salva**: il macropad si riavvia da solo con le novità.

Ogni tasto è una riga: prima la scritta sul display, poi la scorciatoia.

```python
("SALVA", "CTRL+S"),
```

Altri esempi:

```python
("COPIA",   "CTRL+C"),                      # due tasti insieme
("COMMIT",  ["CTRL+SHIFT+G", "TAB"]),       # uno dopo l'altro
("EMAIL",   "TEXT:nome@esempio.it"),        # scrive un testo
("MUTO",    "MUTE"),                        # tasto multimediale
("INDIETRO", "ALT+LEFT"),                   # frecce: UP DOWN LEFT RIGHT
```

La manopola ha tre voci: la scritta, cosa fare girando a **sinistra** e cosa fare girando a **destra**.

```python
"knob": ("VOLUME", "VOL-", "VOL+"),
```

Per aggiungere un profilo copia un blocco intero, da `{` a `},`, e cambialo. L'elenco completo dei nomi dei tasti è all'inizio del file.

**Se sbagli a scrivere** non succede niente di grave: il display dice quale tasto correggere.

## Prima di dare la colpa al macropad

Le scorciatoie sono quelle **predefinite** dei programmi. Se in SolidWorks, NX o VS Code le hai cambiate, scrivi le tue in `config.py`.

`LAYOUT = "it"` vale per la tastiera **italiana** impostata in Windows. Con una tastiera americana scrivi `"us"`.

## Per chi vuole guardare dentro

Il programma è diviso in file piccoli, in [`firmware/CIRCUITPY/macropad`](../../firmware/CIRCUITPY/macropad). Si può provare anche senza scheda, su un macropad simulato:

```
pip install -r firmware/tests/requirements.txt
python -m pytest firmware/tests
```
