# ==============================================================================
# build_enclosure_cadquery.py — Scocca 3D Bicolore (Opzione A) in CadQuery 2.8.0
# ==============================================================================
# Progettata con geometrie prismatiche pulite (estrusioni, tasche, piani inclinati,
# fori cilindrici e raccordi costanti) per massima compatibilita' con:
#   - SolidWorks FeatureWorks (importazione .STEP AP214 -> albero feature nativo)
#   - Siemens NX (Synchronous Modeling / Assieme con cad/macropad_rp2040.step)
#   - Stampa 3D FDM (file .STL gia' orientati sul piatto Z = 0, zero supporti difficili)
# ==============================================================================

import math
import os
import cadquery as cq

CAD_DIR = os.path.dirname(os.path.abspath(__file__))  # cartella di questo script (cad/)
os.makedirs(CAD_DIR, exist_ok=True)

# --- 1. Parametri principali (modificabili liberamente!) ---
PCB_W, PCB_D, PCB_T = 70.0, 74.0, 1.6      # Dimensioni reali PCB KiCad (70x74x1.6 mm)
PCB_R = 4.0                                # Raggio angoli PCB
TOL = 0.25                                 # Gioco stampa 3D FDM per lato

CASE_W = 76.0                              # Larghezza esterna scocca (X: -38..+38)
CASE_D = 80.0                              # Profondita' esterna scocca (Y: -40..+40)
CASE_R = 7.0                               # Raggio esterno concentrico alla PCB
WALL = 2.75                                # Spessore pareti laterali
FLOOR_T = 2.2                              # Spessore fondo base inferiore

TILT_DEG = 9.0                             # Inclinazione ergonomica PCB + tasti
TILT_RAD = math.radians(TILT_DEG)
VISOR_DEG = 35.0                           # Inclinazione visiera schermo IPS 1.14" ST7789 rispetto alla scrivania

# Quota Z del centro della faccia inferiore della PCB (B.Cu) rispetto alla scrivania Z = 0
# Al bordo frontale (v = -37): Z_bcu = 12.6 - 37*sin(9°) = 6.81 mm -> 4.61 mm liberi sotto B.Cu!
Z_PCB_CENTER = 12.6
# Piano di divisione tra Base inferiore (scura) e Guscio superiore (chiaro), inclinato a 9°
SPLIT_Z_LOCAL = 1.6                        # Coincide con la faccia superiore della PCB (F.Cu)

# Coordinate locali sul piano PCB: u = px - 35.0, v = 37.0 - py
M3_HOLES = [
    (-31.2, +33.2),  # H1 (3.8, 3.8)
    (+31.2, +33.2),  # H2 (66.2, 3.8)
    (-31.2, -33.2),  # H3 (3.8, 70.2)
    (+31.2, -33.2),  # H4 (66.2, 70.2)
]
SWITCH_POS = [
    (-19.05, -5.00), (0.0, -5.00), (+19.05, -5.00),    # SW1..SW3 (fila alta)
    (-19.05, -24.05), (0.0, -24.05), (+19.05, -24.05), # SW4..SW6 (fila bassa)
]
ENC_UV = (+22.50, +21.50)   # Albero EC11 (px=57.5, py=15.5)
RGB_UV = (+16.20, +12.40)   # Finestra luce SK6812MINI-E (px=51.2, py=24.6)
USBC_U = -11.00             # Centro USB-C su bordo Nord (px=24.0, py=0.0)
QWIIC_V = +13.00            # Centro Qwiic su bordo Ovest (px=0.0, py=24.0)
BOOT_UV = (-27.20, +5.40)   # Pulsante SW7 BOOT su B.Cu
RST_UV  = (+29.80, +11.50)  # Pulsante SW8 RESET su B.Cu


def pcb_plane(z_offset=0.0):
    """Restituisce un Workplane parallelo alla PCB inclinata di 9° (origine al centro B.Cu + z_offset)."""
    nx, ny, nz = 0.0, -math.sin(TILT_RAD), math.cos(TILT_RAD)
    p = cq.Plane(
        origin=(nx * z_offset, ny * z_offset, Z_PCB_CENTER + nz * z_offset),
        xDir=(1.0, 0.0, 0.0),
        normal=(nx, ny, nz),
    )
    return cq.Workplane(p)


def rounded_rect_wp(wp, w, d, r):
    return wp.rect(w, d).vertices().fillet(r)


# ==============================================================================
# 2. BASE INFERIORE (Guscio scuro, Z=0 piatto sulla scrivania, top inclinato 9°)
# ==============================================================================
print("Costruzione Base Inferiore (base_shell)...")

# Blocco esterno estruso da Z=0 verso l'alto e tagliato con piano inclinato a 9° (faccia F.Cu)
base_outer = (
    cq.Workplane("XY")
    .rect(CASE_W, CASE_D)
    .extrude(34.0)
    .edges("|Z")
    .fillet(CASE_R)
    .edges("<Z")
    .chamfer(0.8)
)
# Taglio netto al piano di divisione inclinato a 9° (z_local = SPLIT_Z_LOCAL = 1.6 mm sopra B.Cu)
cut_above_split = pcb_plane(SPLIT_Z_LOCAL).rect(140.0, 140.0).extrude(60.0)
base = base_outer.cut(cut_above_split)

# Tasca interna (lascia pareti WALL e pavimento piatto FLOOR_T)
inner_w = PCB_W + 2 * TOL
inner_d = PCB_D + 2 * TOL
cavity = (
    cq.Workplane("XY")
    .workplane(offset=FLOOR_T)
    .rect(inner_w, inner_d)
    .extrude(34.0)
    .edges("|Z")
    .fillet(PCB_R + TOL)
)
base = base.cut(cavity)

# 4 colonnette M3 inclinate a 9° su cui appoggia la faccia inferiore della PCB (B.Cu)
for (u, v) in M3_HOLES:
    # Colonna estrusa verso il basso dal piano B.Cu (z_local = 0) fino al pavimento
    boss = (
        pcb_plane(0.0)
        .center(u, v)
        .circle(3.1)
        .extrude(-20.0)
    )
    # Taglia eventuale sporgenza sotto Z = 0
    below_desk = cq.Workplane("XY").rect(140.0, 140.0).extrude(-30.0)
    boss = boss.cut(below_desk)
    base = base.union(boss)

# Fori passanti M3 (Ø 3.4 mm) + sede incassata testa vite M3 dal basso (Ø 6.0 mm, prof. 2.5 mm)
for (u, v) in M3_HOLES:
    hole = pcb_plane(SPLIT_Z_LOCAL + 2.0).center(u, v).circle(1.7).extrude(-30.0)
    base = base.cut(hole)
    # Calcola proiezione (X, Y) del foro sul fondo Z = 0 per la lamatura testa vite
    # Punto su B.Cu: (u, v*cos(9), Z_PCB_CENTER + v*sin(9)), normale (0, -sin(9), cos(9))
    # Intersezione asse vite con Z = 0:
    y_bcu = v * math.cos(TILT_RAD)
    z_bcu = Z_PCB_CENTER + v * math.sin(TILT_RAD)
    t_hit = z_bcu / math.cos(TILT_RAD)
    y_desk = y_bcu + t_hit * math.sin(TILT_RAD)
    cbore = cq.Workplane("XY").center(u, y_desk).circle(3.0).extrude(2.4)
    base = base.cut(cbore)

# Apertura posteriore USB-C (bordo Nord +Y, centrata a u = -11.0, z_local = -2.2 sotto B.Cu)
usbc_slot = (
    pcb_plane(-2.2)
    .transformed(rotate=(90.0, 0.0, 0.0))
    .center(USBC_U, 0.0)
    .slot2D(12.8, 7.2, 0.0)
    .extrude(-48.0)  # verso +Y esterno
)
base = base.cut(usbc_slot)

# Apertura laterale sinistra Qwiic (bordo Ovest -X, centrata a v = +13.0, z_local = -1.6 sotto B.Cu)
# slot2D richiede length >= diameter: length=8.8 mm (orizzontale lungo v), diameter=5.8 mm (altezza), angle=90°
qwiic_slot = (
    pcb_plane(-1.6)
    .transformed(rotate=(0.0, 90.0, 0.0))
    .center(0.0, QWIIC_V)
    .slot2D(8.8, 5.8, 90.0)
    .extrude(-48.0)  # verso -X esterno
)
base = base.cut(qwiic_slot)

# Due forellini sul fondo (Ø 2.6 mm) per premere BOOT (SW7) e RESET (SW8) con una graffetta
for (u, v) in (BOOT_UV, RST_UV):
    pinhole = pcb_plane(0.0).center(u, v).circle(1.3).extrude(-25.0)
    base = base.cut(pinhole)


# ==============================================================================
# 3. GUSCIO SUPERIORE + PIASTRA TASTI 1.5 mm + VISIERA SCHERMO IPS 35° (top_shell)
# ==============================================================================
print("Costruzione Guscio Superiore con Visiera schermo IPS 35° (top_shell)...")

# Corpo principale del guscio superiore (dal piano F.Cu z_local = 1.6 fino a +10.2 mm sopra F.Cu)
TOP_DECK_H = 10.2  # Altezza bordo vaschetta high-profile sopra F.Cu (copre il corpo switch)
top_block = (
    cq.Workplane("XY")
    .rect(CASE_W, CASE_D)
    .extrude(45.0)
    .edges("|Z")
    .fillet(CASE_R)
)
cut_below_split = pcb_plane(SPLIT_Z_LOCAL).rect(140.0, 140.0).extrude(-50.0)
cut_above_deck  = pcb_plane(SPLIT_Z_LOCAL + TOP_DECK_H).rect(140.0, 140.0).extrude(50.0)
top = top_block.cut(cut_below_split).cut(cut_above_deck)

# Svuotamento interno del guscio superiore (lascia soffitto superiore 2.0 mm + pareti WALL)
# Sopra i 6 tasti creiamo la piastra integrata da 1.5 mm a z_local = 1.6 + 3.5 = 5.1 mm!
# Primo svuotamento: zona inferiore sotto la piastra (da F.Cu z=1.6 fino a z=1.6+3.5 = 5.1 mm)
under_plate_cavity = (
    pcb_plane(SPLIT_Z_LOCAL)
    .rect(inner_w - 0.2, inner_d - 0.2)
    .extrude(3.5)
)
top = top.cut(under_plate_cavity)

# Vaschetta incassata tasti (high-profile well: 58.6 x 39.6 mm, da z = 5.1+1.5 = 6.6 fino in cima!)
well_cut = (
    pcb_plane(SPLIT_Z_LOCAL + 5.0)
    .center(0.0, -14.525)
    .rect(58.6, 39.6)
    .extrude(12.0)
)
top = top.cut(well_cut)

# 6 fori quadrati standard MX (14.0 x 14.0 mm) nella piastra da 1.5 mm (z = 5.1..6.6)
for (u, v) in SWITCH_POS:
    mx_hole = pcb_plane(SPLIT_Z_LOCAL + 2.0).center(u, v).rect(14.0, 14.0).extrude(6.0)
    top = top.cut(mx_hole)

# Vano cavo/componenti sopra la barra superiore (EC11 + J2 schermo IPS, da z = 5.1 fino a z = 9.8)
upper_bay = (
    pcb_plane(SPLIT_Z_LOCAL + 3.5)
    .center(0.0, +21.5)
    .rect(inner_w - 4.0, 26.0)
    .extrude(4.7)
)
top = top.cut(upper_bay)

# 4 colonnette con foro inserto filettato ottone M3 (Ø 4.2 mm) nei 4 angoli del guscio superiore
for (u, v) in M3_HOLES:
    t_boss = pcb_plane(SPLIT_Z_LOCAL).center(u, v).circle(3.1).extrude(7.5)
    top = top.union(t_boss)
    t_hole = pcb_plane(SPLIT_Z_LOCAL - 0.5).center(u, v).circle(2.1).extrude(6.5)
    top = top.cut(t_hole)

# --- VISIERA IPS A COLORI 1.14" (240x135 ST7789) INCLINATA A 35° (sopra colonne 1-2, zero interferenze con EC11!) ---
# Modulo IPS reale: PCB 32.5 x 28.0 mm, vetro attivo 25.0 x 14.0 mm -> visiera larga 41.0 mm (3.5 mm di luce dalla manopola!)
visor_base = (
    pcb_plane(SPLIT_Z_LOCAL + TOP_DECK_H - 1.5)
    .center(-11.0, +22.0)
    .sketch()
    .rect(41.0, 23.5)
    .vertices()
    .fillet(2.5)
    .finalize()
    .extrude(21.0)
)
# Taglia la faccia frontale della visiera esattamente a 35° verso l'utente (cornice chiusa su tutti e 4 i lati!)
visor_face_plane = cq.Plane(
    origin=(-11.0, 22.0 * math.cos(TILT_RAD) - (SPLIT_Z_LOCAL + TOP_DECK_H + 10.5) * math.sin(TILT_RAD),
            Z_PCB_CENTER + 22.0 * math.sin(TILT_RAD) + (SPLIT_Z_LOCAL + TOP_DECK_H + 10.5) * math.cos(TILT_RAD)),
    xDir=(1.0, 0.0, 0.0),
    normal=(0.0, -math.sin(math.radians(VISOR_DEG)), math.cos(math.radians(VISOR_DEG))),
)
visor_slash = cq.Workplane(visor_face_plane).rect(65.0, 50.0).extrude(35.0)
visor_pod = visor_base.cut(visor_slash)
top = top.union(visor_pod)

# Finestra vetro attivo IPS 1.14" (26.0 x 15.0 mm) + tasca interna chiusa sul retro (prof. 5.5 mm) dietro la cornice!
oled_window = (
    cq.Workplane(visor_face_plane)
    .rect(26.0, 15.0)
    .extrude(-4.0)
)
oled_pocket = (
    cq.Workplane(visor_face_plane)
    .workplane(offset=-1.6)
    .rect(33.2, 21.5)
    .extrude(-5.5)
)
# Canale cavi interno verticale (non sfonda la parete posteriore della visiera!)
oled_cable_ch = (
    pcb_plane(SPLIT_Z_LOCAL + 4.0)
    .center(-6.0, +22.0)
    .rect(26.0, 9.0)
    .extrude(9.5)
)
top = top.cut(oled_window).cut(oled_pocket).cut(oled_cable_ch)

# Foro circolare per albero/collare manopola EC11 (u = +22.5, v = +21.5)
# Ø 10.5 mm fa passare boccola filettata + dado dell'EC11, mentre la manopola Ø 19 mm gira pulita sopra il deck!
ec11_hole = pcb_plane(SPLIT_Z_LOCAL).center(ENC_UV[0], ENC_UV[1]).circle(5.25).extrude(16.0)
top = top.cut(ec11_hole)

# Finestra pillola luminosa per LED RGB SK6812MINI-E (u = +16.2, v = +12.4)
rgb_win = (
    pcb_plane(SPLIT_Z_LOCAL)
    .center(RGB_UV[0], RGB_UV[1])
    .slot2D(4.6, 2.6, 0.0)
    .extrude(15.0)
)
top = top.cut(rgb_win)


# ==============================================================================
# 4. MANOPOLA ZIGRINATA A BASSO PROFILO PER EC11 (Ø 19.0 mm, foro D-shaft 6.0 mm)
# ==============================================================================
print("Costruzione Manopola EC11 (knob_ec11)...")

KNOB_OD = 19.0
KNOB_H  = 11.0
knob = (
    cq.Workplane("XY")
    .circle(KNOB_OD / 2.0)
    .extrude(KNOB_H)
    .edges(">Z")
    .chamfer(0.8)
)
# Zigrinatura esterna pulita (24 scanalature prismatiche facili per stampa 3D e FeatureWorks)
for i in range(24):
    ang = math.radians(i * (360.0 / 24.0))
    kx = (KNOB_OD / 2.0) * math.cos(ang)
    ky = (KNOB_OD / 2.0) * math.sin(ang)
    flute = (
        cq.Workplane("XY")
        .workplane(offset=1.0)
        .center(kx, ky)
        .circle(0.55)
        .extrude(KNOB_H - 2.2)
    )
    knob = knob.cut(flute)

# Tacca indicatrice superiore sulla faccia della manopola
indicator = (
    cq.Workplane("XY")
    .workplane(offset=KNOB_H - 0.8)
    .center(0.0, 4.8)
    .slot2D(5.5, 1.3, 90.0)
    .extrude(2.0)
)
knob = knob.cut(indicator)

# Foro D-shaft standard EC11 (Ø 6.15 mm tolleranza FDM, appiattimento D a 4.65 mm, prof. 8.5 mm)
d_hole = cq.Workplane("XY").circle(3.08).extrude(8.5)
d_flat = cq.Workplane("XY").center(0.0, 3.08).rect(8.0, 3.0).extrude(8.5)
d_cut = d_hole.cut(d_flat.translate((0.0, -0.05, 0.0)))
# In pratica: foro cilindrico Ø 6.15 mm con parete piatta D (a +1.6 mm dal centro)
knob = knob.cut(
    cq.Workplane("XY")
    .circle(3.08)
    .extrude(8.5)
    .cut(cq.Workplane("XY").center(0.0, 3.1).rect(8.0, 3.0).extrude(8.5))
)

# ==============================================================================
# 5. EXPORT STEP (SolidWorks FeatureWorks / Siemens NX) + STL (Stampa 3D)
# ==============================================================================
out_files = [
    ("enclosure_base", base),
    ("enclosure_top",  top),
    ("knob_ec11",      knob),
]
for name, solid in out_files:
    step_f = os.path.join(CAD_DIR, f"{name}.step")
    stl_f  = os.path.join(CAD_DIR, f"{name}.stl")
    cq.exporters.export(solid, step_f, exportType="STEP")
    cq.exporters.export(solid, stl_f,  exportType="STL", tolerance=0.05, angularTolerance=0.1)
    print(f"  Esportato: {name}.step ({os.path.getsize(step_f)/1024:.1f} KB) + {name}.stl ({os.path.getsize(stl_f)/1024:.1f} KB)")

# Assieme completo (Base + Top + Knob posizionato sull'albero EC11 inclinato a 9°)
knob_pos_plane = pcb_plane(SPLIT_Z_LOCAL + TOP_DECK_H + 1.0).center(ENC_UV[0], ENC_UV[1])
knob_placed = knob.val().located(knob_pos_plane.plane.location)
assy = cq.Assembly(name="macropad_enclosure_assembly")
assy.add(base, name="enclosure_base", color=cq.Color(0.09, 0.20, 0.02, 1.0))  # Forest Ink
assy.add(top,  name="enclosure_top",  color=cq.Color(0.91, 0.92, 0.90, 1.0))  # Fog
assy.add(knob_placed, name="knob_ec11", color=cq.Color(0.16, 0.17, 0.16, 1.0)) # Charcoal
assy_step = os.path.join(CAD_DIR, "enclosure_assembly.step")
assy.save(assy_step)
print(f"  Esportato assieme: enclosure_assembly.step ({os.path.getsize(assy_step)/1024:.1f} KB)")
print("CadQuery 2.8.0 build completata con successo!")
