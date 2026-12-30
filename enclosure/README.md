# Case

> [!WARNING]
> You use this **at your own risk**. No warranty, no liability: [disclaimer](../README.md#disclaimer).

Five printed parts, **no supports**, about 40 g of plastic. Four screws from below hold everything together.

[Leggi in italiano](../docs/it/stampa.md)

![The five parts and everything they hold](../docs/images/exploded.jpg)

| Part | File | Material | Side on the plate |
|---|---|---|---|
| Shell | [`shell.stl`](print/shell.stl) | PLA or PETG, any colour | the visible top |
| Switch plate | [`switch-plate.stl`](print/switch-plate.stl) | same as the shell | the visible top |
| Knob | [`knob.stl`](print/knob.stl) | any colour. The mark on top is a groove: a drop of paint makes it stand out | the visible top |
| Display spacer | [`display-spacer.stl`](print/display-spacer.stl) | any | either |
| Base | [`base.stl`](print/base.stl) | **translucent** PETG or PLA: the light comes out of here | the side with the feet |

The files are **already turned the right way**.

## Printing

**With a Bambu Lab P2S**, open [`macropad-p2s.3mf`](print/macropad-p2s.3mf): two plates, ready to slice. Set the filaments you have and
print. Bambu Studio estimates **56 minutes** for the dark parts and **45 minutes** for the base.

With any other printer:

| Setting | Value |
|---|---|
| Layer height | 0.2 mm, 0.4 mm nozzle |
| Walls | 3 |
| Infill | 15 % |
| Supports | none |
| Plate | a textured one gives a nice finish to the visible faces |

The holes for the four inserts are 4.0 mm wide, for inserts 4 mm long and about 4.6 mm across. With different inserts, change the
hole in `MP_Shell.SLDPRT` and `MP_SwitchPlate.SLDPRT`: each one is a single dimension.

## Files

| Folder | Content |
|---|---|
| [`print`](print) | what to print |
| [`solidworks`](solidworks) | original parts and assembly, SOLIDWORKS 2024. `reference` holds the bought parts and the board |
| [`step`](step) | the printed parts for any other program |

`MP_Assembly.SLDASM` contains the whole macropad with the real board exported from KiCad. It was checked for collisions, also with
the keys and the knob pressed down. The smallest gap between the case and the electronics is 0.4 mm.

## Sizes

| | |
|---|---|
| Case | 67.4 × 75.2 mm, 18 mm high at the front and 27 mm at the back |
| Tilt | 7° |
| Room around the board | 0.35 mm on each side |
| Openings for the switches | 14.05 mm |
| Knob | 19.2 mm across, for a 6 mm D shaft |
