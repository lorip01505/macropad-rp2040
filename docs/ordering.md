# Ordering the board from JLCPCB

> [!WARNING]
> You order **at your own risk**. Check the files, the parts and the price yourself before you pay.
> No warranty, no liability: [disclaimer](../README.md#disclaimer).

It takes about 15 minutes. You get **5 boards, 2 of them assembled**, which is the smallest order JLCPCB accepts.

**Expect about 53 USD plus shipping and taxes**, with the prices of 30 December 2026: [what you pay for](#5-paying).
The cart shows the real figure.

## The three files

| File | What it is |
|---|---|
| [`macropad-rp2040-v2.0-gerbers.zip`](../production/macropad-rp2040-v2.0-gerbers.zip) | the circuit |
| [`macropad-rp2040-v2.0-bom.csv`](../production/macropad-rp2040-v2.0-bom.csv) | the list of parts |
| [`macropad-rp2040-v2.0-cpl.csv`](../production/macropad-rp2040-v2.0-cpl.csv) | where each part goes |

Upload the two `.csv` files as they are: opening and saving them in a spreadsheet can change the numbers.

## 1. The board

Go to [cart.jlcpcb.com/quote](https://cart.jlcpcb.com/quote) and upload the `.zip`. The site reads the size by itself: **62 × 70.5 mm, 2 layers**.
Leave everything as it is, except:

| Item | Choose |
|---|---|
| PCB Qty | **5** |
| PCB Color | **Green**: other colours cost more or take longer |
| Surface Finish | **HASL (with lead)**, or *LeadFree HASL* |
| PCB Thickness | **1.6 mm**: the case is made for it |
| Mark on PCB / Order Number | **Specify a location**: the text `JLCJLCJLCJLC` is already on the board |

## 2. Assembly

Turn on **PCB Assembly** and choose:

| Item | Choose |
|---|---|
| PCBA Type | **Economic** |
| Assembly Side | **Assemble bottom side**: all parts are underneath |
| PCBA Qty | **2** |
| Tooling holes | **Added by Customer** |
| **Confirm Parts Placement** | **Yes**: JLCPCB shows you the board and waits for your approval. It costs very little and is worth a lot |

Press **Next** and upload the bill of materials and the placement file.

## 3. Parts

All parts should be found. The **encoder** and the **display** are not in the list because you solder them yourself
([building](building.md)). Some parts are *Extended*: they have a small fixed fee, already in the figure above.
If a part is out of stock, look at the table at the end before replacing it.

## 4. The check that matters

The next page shows the board **from below** with the parts drawn on it. Compare it with this picture:

![What to check](images/pcb-check.png)

These parts have a direction, and the board has a white mark for each one:

| | Reference | Part | How it must sit |
|---|---|---|---|
| **A** | C1, C3, C4 | yellow tantalum capacitors | the **stripe** next to the **+**. The most important check: reversed, they overheat |
| **B** | D1, D9, D2 | diodes and green light | the **band** on the closed side of the white frame |
| **C** | U1, U3, U4 | USB protection, processor, memory | the **dot** next to the white triangle |
| **D** | D3 … D8 | RGB lights | the **cut corner** next to the white `L` |
| | U2, J1, J3 | regulator, USB-C, Qwiic | the legs on their pads, the openings towards the edge |

The angles in the placement file come from comparing every part, pad by pad, with the
JLCEDA/EasyEDA Official Library ([lceda.cn](https://lceda.cn/), [easyeda.com](https://easyeda.com)), so they are expected to be right.
JLCPCB does the mounting, though: **if a part is turned, turn it back** with the arrows on the page or write it in the notes.

## 5. Paying

| What | USD |
|---|---:|
| 5 bare boards | 4 |
| Machine set-up and stencil | 10 |
| 7 kinds of *Extended* parts, about 3 each | 21 |
| All the parts for two boards | 17 |
| Soldering and placement check | 1 |
| **Total** | **53** |

*Extended* parts are not already on the machine: somebody has to load each kind by hand. Here they are the RP2040, the crystal, the USB
socket, the RGB lights, the key sockets, the fuse and the Qwiic socket. JLCPCB may add about 4 USD if the tabs of the USB socket are
soldered by hand.

- **Most of the cost is fixed.** Having all five boards assembled instead of two adds only about 16 USD.
- **To spend less**, clear the tick of **J3** in the parts list: about 4 USD less, and you lose only the Qwiic port.
- **Not to spend more**, keep *Economic*, green and two layers. *Standard* assembly alone adds about 40 USD.

The cheapest shipping is fine. Orders to the European Union also pay VAT and, since 2026, a duty of 3 EUR and a fee of 2 EUR for each
kind of goods in the parcel, in the cart or to the courier.

## If a part is missing

| Reference | What you can use |
|---|---|
| small resistors and capacitors | the **same value and size**, with an equal or higher voltage |
| C1, C3, C4 | tantalum, 10 µF, at least 16 V, case A (3216), ESR between 1 and 4 Ω. **Not** ceramic: the design relies on that resistance |
| SW1 … SW6 | *Kailh CPG151101S11* sockets of any colour |
| U4 | W25Q128 or W25Q64 in the wide SOIC-8 package (208 mil) |
| D3 … D8, U1, U3, Y1, J1 | nothing: wait until they are back |

## Making the files again

After a change in KiCad, this command checks the project and writes the three files again:

```
python production/make_files.py
```
