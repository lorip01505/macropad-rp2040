# SPDX-License-Identifier: MIT
"""Checks the KiCad project and makes the files that JLCPCB asks for.

    python production/make_files.py

It needs KiCad 10 and nothing else. It stops if the electrical or the layout rules find a problem.
"""

import csv
import math
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMATIC = ROOT / "hardware" / "macropad-rp2040.kicad_sch"
BOARD = ROOT / "hardware" / "macropad-rp2040.kicad_pcb"
NAME = "macropad-rp2040-v2.0"
LAYERS = "F.Cu,B.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts"

# KiCad and JLCPCB do not draw every part at the same angle or from the same centre.
# These values bring one onto the other. They come from comparing, pad by pad, the KiCad footprints
# with those of the same parts in the JLCEDA/EasyEDA Official Library
# (https://lceda.cn/ and https://easyeda.com), read on 29 December 2026. Parts that are not here match.
TURNS = {
    "C85364": 180,              # U1, SOT-23-6
    "C6186": 180,               # U2, SOT-223
    "C97521": 270,              # U4, SOIC-8
}
SHIFTS = {
    "C165948": (0.0, 1.571),    # J1, USB-C: millimetres in the footprint, Y towards its pads
    "C160404": (0.0, 0.062),    # J3, Qwiic
}


def find_kicad():
    """Path of kicad-cli, on Windows, macOS or Linux."""
    found = shutil.which("kicad-cli")
    candidates = [Path(found)] if found else []
    candidates += sorted(Path("C:/Program Files/KiCad").glob("*/bin/kicad-cli.exe"), reverse=True)
    candidates.append(Path("/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"))
    for candidate in candidates:
        if candidate.exists():
            return str(candidate)
    sys.exit("kicad-cli not found: install KiCad 10")


def run(*arguments):
    done = subprocess.run([KICAD, *map(str, arguments)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if done.returncode:
        sys.exit("kicad-cli %s\n%s%s" % (" ".join(map(str, arguments[:3])), done.stdout, done.stderr))
    return done.stdout


def read_parts(folder):
    """Every part of the schematic with its order codes."""
    listing = folder / "parts.csv"
    fields = "Reference,Value,Footprint,LCSC,Manufacturer,MPN,JLCPCB"
    run("sch", "export", "bom", "--fields", fields, "--labels", fields, "--exclude-dnp",
        "--ref-range-delimiter", "", "--output", listing, SCHEMATIC)
    parts = {}
    with open(listing, encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            for reference in row["Reference"].split(","):
                parts[reference.strip()] = dict(row, Reference=reference.strip())
    return parts


def by_number(reference):
    letters = reference.rstrip("0123456789")
    return letters, int(reference[len(letters):] or 0)


def write_bill(parts):
    """Bill of materials: one line for each order code."""
    groups = {}
    for reference, part in parts.items():
        if part["JLCPCB"] != "Hand":
            groups.setdefault(part["LCSC"], []).append(reference)
    path = ROOT / "production" / (NAME + "-bom.csv")
    with open(path, "w", encoding="utf-8", newline="") as file:
        table = csv.writer(file, lineterminator="\n")
        table.writerow(["Comment", "Designator", "Footprint", "JLCPCB Part #", "Manufacturer", "MPN", "JLCPCB class", "Quantity"])
        for code, references in sorted(groups.items(), key=lambda item: by_number(min(item[1], key=by_number))):
            references.sort(key=by_number)
            first = parts[references[0]]
            values = {parts[reference]["Value"] for reference in references}
            comment = first["Value"] if len(values) == 1 else first["MPN"]
            table.writerow([comment, ",".join(references), first["Footprint"].split(":")[-1], code,
                            first["Manufacturer"], first["MPN"], first["JLCPCB"], len(references)])
    return path, len(groups)


def write_places(parts, folder):
    """Position and angle of each part, in the way JLCPCB measures them."""
    exported = folder / "places.csv"
    run("pcb", "export", "pos", "--format", "csv", "--units", "mm", "--side", "both", "--exclude-dnp",
        "--output", exported, BOARD)
    path = ROOT / "production" / (NAME + "-cpl.csv")
    count = 0
    with open(exported, encoding="utf-8-sig", newline="") as source, open(path, "w", encoding="utf-8", newline="") as file:
        table = csv.writer(file, lineterminator="\n")
        table.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
        for row in sorted(csv.DictReader(source), key=lambda row: by_number(row["Ref"])):
            part = parts.get(row["Ref"])
            if part is None or part["JLCPCB"] == "Hand":
                continue
            angle = float(row["Rot"])
            bottom = row["Side"].lower() == "bottom"
            across, along = SHIFTS.get(part["LCSC"], (0.0, 0.0))
            if bottom:
                along = -along
            turn = math.radians(angle)
            x = float(row["PosX"]) + across * math.cos(turn) - along * math.sin(turn)
            y = float(row["PosY"]) + across * math.sin(turn) + along * math.cos(turn)
            # Seen from below, a bottom part turns the other way and starts from 180 degrees.
            angle = (180 - angle if bottom else angle) + TURNS.get(part["LCSC"], 0)
            table.writerow([row["Ref"], "%.3f" % x, "%.3f" % y, "Bottom" if bottom else "Top", "%g" % (angle % 360)])
            count += 1
    return path, count


def write_gerbers(folder):
    """Copper, mask, paste, silkscreen, outline and drill files in one archive."""
    plots = folder / "gerbers"
    plots.mkdir()
    run("pcb", "export", "gerbers", "--layers", LAYERS, "--subtract-soldermask", "--output", str(plots) + "/", BOARD)
    run("pcb", "export", "drill", "--format", "excellon", "--excellon-separate-th", "--output", str(plots) + "/", BOARD)
    path = ROOT / "production" / (NAME + "-gerbers.zip")
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        for file in sorted(plots.iterdir()):
            archive.write(file, file.name)
    return path, len(list(plots.iterdir()))


def main():
    with tempfile.TemporaryDirectory() as name:
        folder = Path(name)
        run("sch", "erc", "--severity-all", "--exit-code-violations", "--output", folder / "erc.rpt", SCHEMATIC)
        print("electrical rules: no problems")
        run("pcb", "drc", "--severity-all", "--all-track-errors", "--schematic-parity", "--exit-code-violations",
            "--output", folder / "drc.rpt", BOARD)
        print("layout rules: no problems")
        parts = read_parts(folder)
        for path, count in (write_gerbers(folder), write_bill(parts), write_places(parts, folder)):
            print("%s: %d" % (path.relative_to(ROOT), count))


if __name__ == "__main__":
    KICAD = find_kicad()
    main()
