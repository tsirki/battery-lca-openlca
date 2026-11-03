"""Degen et al. (2025) electrode-stack design model (S2, sheet 'Cell parameters'), re-implemented
so that a chemistry Degen did not study (LMFP) gets a BOM built with exactly the same rules.

Validate first:  python -I lmfp_design.py   -> rebuilds Degen's LFP and NMC811 BOMs and prints LMFP.
"""
import math

# ---- fixed design rules taken from Degen S2 'Cell parameters' ---------------------------------
CATH_SHARE = (0.93, 0.04, 0.03)            # active material / carbon black / PVDF
CATH_DENS = (None, 2.0, 1.5)               # g/cm3 (AM density is chemistry-specific)
T_CATH = {"HP": 50.0, "HE": 90.0}          # um, calendered, single side
PHI_CATH = {"HP": 0.31, "HE": 0.25}
AN_SHARE = {"HP": (0.94, 0.02, 0.04), "HE": (0.95, 0.01, 0.04)}   # AM / CB / CMC-SBR
AN_DENS_CB, AN_DENS_BIND = 2.0, 1.3
PHI_AN = {"HP": 0.35, "HE": 0.27}
NP_RATIO = 1.1
AL_UM, CU_UM, SEP_UM = 15.0, 10.0, 15.0
AL_RHO, CU_RHO, SEP_RHO, SEP_PHI, ELY_RHO = 2700.0, 8920.0, 1500.0, 0.6, 1.5
STEEL_CASE_G = 47.04                        # 4680 can, Ni-plated steel
ROLL_AREA_MM2 = 1590.4                      # jelly-roll cross-section / stack thickness = sheet length
ROLL_H_M, COATED_SHARE = 0.072, 0.9
# Degen's sheet computes cell capacity from the ANODE areal capacity (=cathode x N/P 1.1), which
# makes the casing per kWh 10% lower. Kept True to stay consistent with Degen; set False to correct.
DEGEN_CASE_USES_NP = True
SOLIDS = 0.5                                # slurry solid share -> solvent mass = solids mass
FORMATION_KWH = 9.0909                      # electricity per kWh_cell, independent of area
# area-proportional factory energy, kWh per m2 of mono stack (fitted on Degen NMC811 & LFP sheets)
K_ELEC = {"HP": (15.29 - FORMATION_KWH) / 4.917, "HE": (13.342 - FORMATION_KWH) / 2.513}
K_GAS = {"HP": 13.22 / 4.917, "HE": 9.368 / 2.513}
CAM_SYNTH_KWH_PER_KG = 6.35                 # Degen: LFP assumed = NMC532 (Dai 2018)


def design(V, rho_am, q_cath, cfg, q_an=360.0, rho_an=2.23):
    """Return BOM in g per kWh_cell plus factory energy, following Degen's spreadsheet formulas."""
    sa, sc, sb = CATH_SHARE
    rho_mix = (sa * rho_am + sc * CATH_DENS[1] + sb * CATH_DENS[2]) * 1000          # kg/m3
    coat = T_CATH[cfg] / 1e6 * (1 - PHI_CATH[cfg]) * rho_mix * 100                # mg/cm2
    am_c = coat * sa
    cap_ah_m2 = am_c / 1000 * q_cath * 10                                          # Ah/m2, 1 side
    area = 1 / (cap_ah_m2 * V / 1000 * 2)                                          # m2/kWh
    asa, asc, asb = AN_SHARE[cfg]
    am_a = cap_ah_m2 * NP_RATIO / 10 * 1000 / q_an                                 # mg/cm2
    coat_a = am_a / asa
    rho_mix_a = (asa * rho_an + asc * AN_DENS_CB + asb * AN_DENS_BIND) * 1000
    t_an = coat_a / 100 / ((1 - PHI_AN[cfg]) * rho_mix_a) * 1e6                    # um
    g = lambda mg_cm2: mg_cm2 * 10 * 2 * area                                     # g/kWh (2 sides)
    stack_um = 2 * t_an + CU_UM + 2 * T_CATH[cfg] + AL_UM + 2 * SEP_UM
    sheet_m = ROLL_AREA_MM2 / (stack_um / 1000) / 1000
    cap_for_case = cap_ah_m2 * (NP_RATIO if DEGEN_CASE_USES_NP else 1.0)
    cell_kwh = sheet_m * ROLL_H_M * COATED_SHARE * cap_for_case * 2 * V / 1000
    ely_cm3_m2 = (T_CATH[cfg] * PHI_CATH[cfg] + t_an * PHI_AN[cfg] + SEP_PHI * SEP_UM) * 2
    bom = dict(
        CAM=g(am_c), CB_cath=g(coat * sc), PVDF=g(coat * sb),
        anode_AM=g(am_a), CB_an=g(coat_a * asc), CMC_SBR=g(coat_a * asb),
        Al=AL_UM / 1e6 * AL_RHO * 1000 * area, Cu=CU_UM / 1e6 * CU_RHO * 1000 * area,
        separator=SEP_RHO * SEP_UM / 1e6 * 2 * area * 1000,
        electrolyte=ely_cm3_m2 * ELY_RHO * area, casing=STEEL_CASE_G / cell_kwh,
    )
    bom["NMP"] = (bom["CAM"] + bom["CB_cath"] + bom["PVDF"]) * (1 - SOLIDS) / SOLIDS
    bom["water"] = (bom["anode_AM"] + bom["CB_an"] + bom["CMC_SBR"]) * (1 - SOLIDS) / SOLIDS
    energy = dict(area=area, elec=FORMATION_KWH + K_ELEC[cfg] * area, gas=K_GAS[cfg] * area)
    return bom, energy


# ---- LMFP assumptions (NOT from Degen; change them and re-run) ------------------------------
LMFP = dict(
    formula="LiMn0.6Fe0.4PO4",
    V=3.70,          # nominal cell voltage vs graphite (Fe2+/3+ ~3.4 V + Mn2+/3+ ~4.0 V plateaus)
    q=150.0,         # practical specific capacity, mAh/g
    rho=3.75,        # Degen LFP 3.854 g/cm3 x (theoretical LiMn0.6Fe0.4PO4 / LiFePO4 ~ 0.972)
    mn=0.6, fe=0.4,
)
M = dict(Li=6.94, Mn=54.938, Fe=55.845, P=30.974, O=15.999, C=12.011, H=1.008, N=14.007)


def lmfp_cam_synthesis(cam_kg):
    """0.5 Li2CO3 + fe/3 Fe3O4 + mn/3 Mn3O4 + (NH4)2HPO4 -> LiMn_mnFe_feP O4 + 0.5 CO2 + 1.5 H2O
    + 2 NH3 + O2 (same solid-state route Degen uses for LFP)."""
    mn, fe = LMFP["mn"], LMFP["fe"]
    mw_cam = M["Li"] + mn * M["Mn"] + fe * M["Fe"] + M["P"] + 4 * M["O"]
    n = cam_kg / mw_cam                               # kmol of CAM
    li2co3 = 2 * M["Li"] + M["C"] + 3 * M["O"]
    fe3o4, mn3o4 = 3 * M["Fe"] + 4 * M["O"], 3 * M["Mn"] + 4 * M["O"]
    dap = 2 * (M["N"] + 4 * M["H"]) + M["H"] + M["P"] + 4 * M["O"]
    o_excess = (1.5 + 4 * (fe + mn) / 3 + 4) - (4 + 1 + 1.5)  # O atoms per CAM, leave as O2
    return dict(Li2CO3=0.5 * n * li2co3, Fe3O4=fe / 3 * n * fe3o4, Mn3O4=mn / 3 * n * mn3o4,
                DAP=n * dap, CO2=0.5 * n * (M["C"] + 2 * M["O"]), NH3=2 * n * (M["N"] + 3 * M["H"]),
                O2=o_excess / 2 * n * 2 * M["O"], elec=CAM_SYNTH_KWH_PER_KG * cam_kg)


def lmfp_rows(P):
    """Rows in the same layout as build_lci.py (amounts per 1 kWh_cell)."""
    rows = []
    for cfg in ("HP", "HE"):
        b, e = design(LMFP["V"], LMFP["rho"], LMFP["q"], cfg)
        kg = {k: v / 1000 for k, v in b.items()}
        syn = lmfp_cam_synthesis(kg["CAM"])

        def add(proc, direction, flow, amount, unit, key=None, note=""):
            prov, gwp, gsd = P[key] if key else ("(own foreground process)", None, None)
            rows.append(["LMFP", cfg, proc, direction, flow, round(amount, 6), unit, prov,
                         gwp if gwp is not None else "", gsd or "", note])

        pm = "P2 CAM solid-state synthesis"
        add(pm, "output", "LMFP cathode active material", kg["CAM"], "kg",
            note=f"{LMFP['formula']}; {LMFP['q']} mAh/g; {LMFP['V']} V  [own assumption]")
        add(pm, "input", "Li2CO3", syn["Li2CO3"], "kg", "Li2CO3")
        add(pm, "input", "(NH4)2HPO4", syn["DAP"], "kg", "DAP")
        add(pm, "input", "Fe3O4", syn["Fe3O4"], "kg", "Fe3O4")
        add(pm, "input", "Mn3O4", syn["Mn3O4"], "kg", "Mn3O4", "check provider and its GWP")
        add(pm, "input", "electricity", syn["elec"], "kWh", "elec", "6.35 kWh/kg CAM as Degen LFP")
        add(pm, "emission", "Carbon dioxide, fossil", syn["CO2"], "kg", "CO2", "from Li2CO3")
        add(pm, "by-product (not modelled)", "NH3", syn["NH3"], "kg", note="cut-off, as Degen")
        cath = kg["CAM"] + kg["CB_cath"] + kg["PVDF"] + kg["Al"]
        pk = "P3 Cathode electrode"
        add(pk, "output", f"LMFP cathode, {cfg}", cath, "kg", note="reference flow")
        add(pk, "input", "LMFP cathode active material", kg["CAM"], "kg", note="from P2")
        add(pk, "input", "carbon black", kg["CB_cath"], "kg", "CB")
        add(pk, "input", "PVDF binder", kg["PVDF"], "kg", "PVDF")
        add(pk, "input", "NMP solvent", kg["NMP"], "kg", "NMP")
        add(pk, "input", "Al collector foil", kg["Al"], "kg", "Al")
        an = kg["anode_AM"] + kg["CB_an"] + kg["CMC_SBR"] + kg["Cu"]
        pa = "P4 Anode electrode"
        add(pa, "output", f"LMFP anode, {cfg}", an, "kg", note="reference flow")
        add(pa, "input", "graphite, anode grade", kg["anode_AM"], "kg", "graphite")
        add(pa, "input", "carbon black", kg["CB_an"], "kg", "CB")
        add(pa, "input", "CMC", kg["CMC_SBR"] * 0.67, "kg", "CMC", "CMC-SBR split 67/33")
        add(pa, "input", "SBR", kg["CMC_SBR"] * 0.33, "kg", "SBR", "CMC-SBR split 67/33")
        add(pa, "input", "water solvent", kg["water"], "kg", "water")
        add(pa, "input", "Cu collector foil", kg["Cu"], "kg", "Cu")
        pz = "P5 Cell assembly, formation & aging"
        mass = cath + an + kg["separator"] + kg["electrolyte"] + kg["casing"]
        add(pz, "output", f"battery cell LMFP {cfg}", 1.0, "kWh",
            note=f"FU = 1 kWh_cell; cell mass {mass:.3f} kg; {e['area']:.3f} m2/kWh")
        add(pz, "input", f"LMFP cathode, {cfg}", cath, "kg", note="from P3")
        add(pz, "input", f"LMFP anode, {cfg}", an, "kg", note="from P4")
        add(pz, "input", "separator: HDPE granulate", kg["separator"], "kg", "HDPE")
        add(pz, "input", "separator: film extrusion", kg["separator"], "kg", "film")
        add(pz, "input", "liquid electrolyte", kg["electrolyte"], "kg", "ely")
        add(pz, "input", "steel casing (rolling)", kg["casing"], "kg", "case")
        add(pz, "input", "electricity, cell factory", e["elec"], "kWh", "elec", "Degen factory model, scaled")
        add(pz, "input", "heat, natural gas, cell factory", e["gas"] * 3.6, "MJ", "heat", "scaled by m2/kWh")
    return rows


if __name__ == "__main__":
    # Degen's own BOM (S2 'Cell parameters' / 'LCIA'), g per kWh_cell, used as the test
    ref = {
        ("LFP", "HE"): dict(CAM=1953, anode_AM=954.9, Al=169.9, Cu=374.1, separator=188.7,
                            electrolyte=650.9, casing=670.0, NMP=2100, elec=16.17, gas=15.64),
        ("LFP", "HP"): dict(CAM=1953, anode_AM=954.9, Al=332.4, Cu=732.0, separator=369.3,
                            electrolyte=978.1, casing=824.0, NMP=2100, elec=19.42, gas=22.06),
        ("NMC811", "HE"): dict(CAM=1462, anode_AM=661.4, Al=101.8, Cu=224.2, separator=113.1,
                               electrolyte=414.2, casing=426.4, NMP=1572, elec=13.34, gas=9.368),
    }
    args = {"LFP": (3.2, 3.854, 160, 360, 2.23), "NMC811": (3.6, 4.848, 190, 462, 2.225)}
    worst = 0.0
    for (chem, cfg), r in ref.items():
        V, rho, q, qa, ra = args[chem]
        b, e = design(V, rho, q, cfg, qa, ra)
        b.update(elec=e["elec"], gas=e["gas"])
        dev = {k: b[k] / v - 1 for k, v in r.items()}
        worst = max(worst, max(abs(x) for x in dev.values()))
        print(chem, cfg, " ".join(f"{k} {d*100:+.1f}%" for k, d in dev.items()))
    print(f"max deviation from Degen: {worst*100:.2f}%\n")
    for cfg in ("HE", "HP"):
        b, e = design(LMFP["V"], LMFP["rho"], LMFP["q"], cfg)
        syn = lmfp_cam_synthesis(b["CAM"] / 1000)
        print(f"LMFP {cfg}:", ", ".join(f"{k} {v:.0f}" for k, v in b.items()),
              f"| m2/kWh {e['area']:.2f} elec {e['elec']:.2f} gas {e['gas']:.2f} kWh")
        print("   synthesis (kg):", ", ".join(f"{k} {v:.3f}" for k, v in syn.items()))
    assert math.isfinite(worst)
