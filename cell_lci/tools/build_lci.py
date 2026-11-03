"""Build an openLCA-ready LCI table from Degen et al. (2025) Supplement S2, sheet 'LCIA'.

Usage (run from this folder, so lmfp_design.py is importable):
    pip install openpyxl
    python build_lci.py <jiec13594-sup-0002-suppmat.xlsx> ../data/LCI_degen2025_openLCA.csv
All amounts are per 1 kWh_cell. Values are read straight from the Excel file (no retyping).
"""
import csv
import sys

import openpyxl

S2, OUT = sys.argv[1], sys.argv[2]
ws = openpyxl.load_workbook(S2, data_only=True, read_only=True)["LCIA"]
grid = {i: row for i, row in enumerate(ws.iter_rows(max_col=20, values_only=True), 1)}

COLS = {  # column index (0-based) in sheet 'LCIA'
    ("NCA", "HP"): 3, ("NCA", "HE"): 4, ("NMC532", "HP"): 5, ("NMC532", "HE"): 6,
    ("NMC622", "HP"): 7, ("NMC622", "HE"): 8, ("NMC811", "HP"): 9, ("NMC811", "HE"): 10,
    ("NMC900", "HP"): 11, ("NMC900", "HE"): 12, ("LFP", "HP"): 13, ("LFP", "HE"): 14,
    ("NaNFM442", "HP"): 15, ("NaNFM442", "HE"): 16,
}
EL = "market group for electricity, high voltage (RER)"
NG = "market group for heat, district or industrial, natural gas (RER)"
# key: (ecoinvent provider used by Degen, Degen GWP per unit [ReCiPe 2016 H], GSD^2 from S2)
P = {
    "NiSO4": ("market for nickel sulfate (GLO)", 5.451, 1.17),
    "MnSO4": ("market for manganese sulfate (GLO)", 0.9074, 1.11),
    "CoSO4": ("market for cobalt sulfate (CN)", 31.43, 1.06),
    "Al2SO4": ("market for aluminium sulfate, powder", 0.5765, 1.36),
    "NaOH": ("market for sodium hydroxide, without water, in 50% solution state (RER)", 0.9064, 1.36),
    "NH4OH": ("market for ammonia, anhydrous, liquid (RER)", 2.929, 1.36),
    "water": ("market for water, deionised (RER)", 0.0004238, 1.23),
    "heat": (NG, 0.2075 / 3.6, 1.23),
    "elec": (EL, 0.3204, 1.28),
    "Li2CO3": ("market for lithium carbonate (GLO)", 8.108, 1.36),
    "LiOH": ("market for lithium hydroxide (GLO)", 15.56, 1.23),
    "O2": ("(no provider in Degen: zero burden)", 0.0, None),
    "DAP": ("market for diammonium phosphate (RER)", 1.617, 1.36),
    "Fe3O4": ("market for magnetite (GLO)", 1.004, 1.36),
    "CB": ("market for carbon black (GLO)", 2.51, 1.06),
    "PVDF": ("market for polyvinylfluoride (GLO)  [proxy for PVDF]", 16.53, 1.23),
    "NMP": ("market for N-methyl-2-pyrrolidone (GLO)", 9.087, 1.23),
    "Al": ("market for aluminium collector foil, for Li-ion battery (GLO)", 16.25, 1.36),
    "Cu": ("market for copper collector foil, for Li-ion battery (GLO)", 9.09, 1.36),
    "graphite": ("market for anode, graphite, for Li-ion battery (CN)", 8.248, 1.06),
    "Si": ("market for silicon, metallurgical grade (GLO)  [proxy for SiO]", 11.7, 1.36),
    "CMC": ("market for carboxymethyl cellulose, powder (GLO)", 4.433, 1.06),
    "SBR": ("market for synthetic rubber (GLO)", 3.448, 1.06),
    "HDPE": ("market for polyethylene, high density, granulate (GLO)", 3.225, 1.36),
    "film": ("market for extrusion, plastic film (GLO)", 0.569, 1.36),
    "ely": ("market for electrolyte, for Li-ion battery (GLO)", 5.798, 1.36),
    "case": ("market for sheet rolling, steel (GLO)  [Degen: rolling only, no steel]", 0.3984, 1.36),
    "FeSO4": ("market for iron sulfate (RER)", 0.1592, 1.28),
    "Na2CO3": ("market for soda ash, light (RER)", 0.3543, 1.32),
    "hardC": ("market for activated carbon, granular (GLO)  [proxy for hard carbon]", 3.418, 1.31),
    "Mn3O4": ("SEARCH ecoinvent for a manganese oxide (e.g. 'manganese(III) oxide'); "
              "GWP here = PLACEHOLDER (MnSO4 value)", 0.9074, 1.36),
    "CO2": ("ELEMENTARY: Carbon dioxide, fossil (air)", 1.0, None),
}
CMC_SHARE = 0.67  # solves 4.108 = w*4.433 + (1-w)*3.448 (Degen's CMC-SBR mix)


def v(row, col):
    x = grid[row][col]
    return float(x) if isinstance(x, (int, float)) else 0.0


rows = []
for (chem, cfg), c in COLS.items():
    is_lfp = chem == "LFP"
    is_sib = chem.startswith("Na")
    li_src = "Li2CO3" if chem in ("NMC532", "NMC622") else ("Na2CO3" if is_sib else "LiOH")
    li_row = {"Li2CO3": 16, "LiOH": 17, "Na2CO3": 18}[li_src]

    def add(proc, direction, flow, amount, unit, key=None, note=""):
        if amount == 0:
            return
        prov, gwp, gsd = P[key] if key else ("(own foreground process)", None, None)
        rows.append([chem, cfg, proc, direction, flow, round(amount, 6), unit, prov,
                     gwp if gwp is not None else "", gsd or "", note])

    if not is_lfp:
        pc = "P1 Precursor co-precipitation"
        add(pc, "output", f"{chem} hydroxide precursor", v(23, c), "kg", note="reference flow")
        for k, r in (("NiSO4", 24), ("MnSO4", 25), ("CoSO4", 26), ("Al2SO4", 27), ("FeSO4", 28),
                     ("NaOH", 29)):
            add(pc, "input", k, v(r, c), "kg", k)
        add(pc, "input", "NH4OH", v(30, c), "kg", "NH4OH", "Degen maps full NH4OH mass to anhydrous NH3")
        add(pc, "input", "water (loss)", v(31, c), "kg", "water", "litres taken as kg")
        add(pc, "input", "heat, natural gas", v(32, c) * 3.6, "MJ", "heat", "11.32 kWh/kg precursor (Dai 2018)")
        add(pc, "by-product (not modelled)", "Na2SO4", v(34, c), "kg", note="cut-off: no burden, no credit")
        add(pc, "by-product (not modelled)", "NH3", v(33, c), "kg", note="cut-off in Degen")
        pm = "P2 CAM calcination"
        add(pm, "output", f"{chem} cathode active material", v(15, c), "kg", note="reference flow")
        add(pm, "input", f"{chem} hydroxide precursor", v(23, c), "kg", note="from P1")
        add(pm, "input", li_src, v(li_row, c), "kg", li_src)
        add(pm, "input", "oxygen", v(19, c), "kg", "O2", "add 'market for oxygen, liquid' if you want")
        add(pm, "input", "electricity", v(20, c), "kWh", "elec", "6.35 (Li2CO3) / 7.26 (LiOH) kWh/kg CAM")
        add(pm, "emission", "Carbon dioxide, fossil", v(21, c), "kg", "CO2", "from carbonate decomposition")
    else:
        pm = "P2 CAM solid-state synthesis"
        add(pm, "output", "LFP cathode active material", v(36, c), "kg", note="reference flow")
        add(pm, "input", "Li2CO3", v(37, c), "kg", "Li2CO3")
        add(pm, "input", "(NH4)2HPO4", v(40, c), "kg", "DAP")
        add(pm, "input", "Fe3O4", v(41, c), "kg", "Fe3O4")
        add(pm, "input", "electricity", v(43, c), "kWh", "elec", "6.35 kWh/kg CAM, assumed = NMC532")
        add(pm, "emission", "Carbon dioxide, fossil", v(45, c), "kg", "CO2", "from Li2CO3 decomposition")
        add(pm, "by-product (not modelled)", "NH3", v(47, c), "kg", note="cut-off in Degen")
    cam = v(36, c) if is_lfp else v(15, c)

    pk = "P3 Cathode electrode"
    add(pk, "output", f"{chem} cathode, {cfg}", v(9, c), "kg", note="reference flow (CAM+CB+PVDF+Al)")
    add(pk, "input", f"{chem} cathode active material", cam, "kg", note="from P2")
    add(pk, "input", "carbon black", v(12, c), "kg", "CB")
    add(pk, "input", "PVDF binder", v(13, c), "kg", "PVDF")
    add(pk, "input", "NMP solvent", v(14, c), "kg", "NMP", "Degen base: 0% recovery -> use (1-nmp_rec)")
    add(pk, "input", "Al collector foil", v(10, c), "kg", "Al")

    pa = "P4 Anode electrode"
    add(pa, "output", f"{chem} anode, {cfg}", v(49, c), "kg", note="reference flow")
    add(pa, "input", "graphite, anode grade", v(53, c), "kg", "graphite")
    add(pa, "input", "hard carbon", v(55, c), "kg", "hardC")
    add(pa, "input", "SiO", v(54, c), "kg", "Si")
    add(pa, "input", "carbon black", v(57, c), "kg", "CB")
    add(pa, "input", "CMC", v(58, c) * CMC_SHARE, "kg", "CMC", "CMC-SBR split 67/33")
    add(pa, "input", "SBR", v(58, c) * (1 - CMC_SHARE), "kg", "SBR", "CMC-SBR split 67/33")
    add(pa, "input", "water solvent", v(59, c), "kg", "water")
    add(pa, "input", "Cu collector foil", v(50, c), "kg", "Cu")
    add(pa, "input", "Al collector foil (anode, SIB)", v(51, c), "kg", "Al")

    pz = "P5 Cell assembly, formation & aging"
    add(pz, "output", f"battery cell {chem} {cfg}", 1.0, "kWh",
        note=f"FU = 1 kWh_cell; cell mass {v(6, c):.3f} kg")
    add(pz, "input", f"{chem} cathode, {cfg}", v(9, c), "kg", note="from P3")
    add(pz, "input", f"{chem} anode, {cfg}", v(49, c), "kg", note="from P4")
    add(pz, "input", "separator: HDPE granulate", v(60, c), "kg", "HDPE")
    add(pz, "input", "separator: film extrusion", v(60, c), "kg", "film")
    add(pz, "input", "liquid electrolyte", v(61, c), "kg", "ely")
    add(pz, "input", "liquid electrolyte (NaPF6, proxy: Li-ion electrolyte)", v(62, c), "kg", "ely")
    add(pz, "input", "steel casing (rolling)", v(64, c), "kg", "case", "consider adding steel itself")
    add(pz, "input", "electricity, cell factory", v(66, c), "kWh", "elec", "Degen FFB factory model")
    add(pz, "input", "heat, natural gas, cell factory", v(67, c) * 3.6, "MJ", "heat", "dry rooms, drying")

from lmfp_design import lmfp_rows  # noqa: E402  (Degen design model applied to LMFP)

rows += lmfp_rows(P)

with open(OUT, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["chemistry", "config", "process", "direction", "flow", "amount", "unit",
                "ecoinvent_3.10_provider_(Degen)", "Degen_GWP_per_unit_kgCO2e", "GSD2", "note"])
    w.writerows(rows)
print(f"{len(rows)} rows -> {OUT}")
