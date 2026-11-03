#!/usr/bin/env python3
"""
Second Life vs Recycling of an EV battery at end of first life
==============================================================

A teaching LCA model that is built in openLCA through the IPC server
(olca-ipc 2.x), calculated there, and analysed for:

  1. GWP100 of both scenarios (same functional unit)
  2. Hotspots: contribution of each life-cycle stage and of each process
  3. Sensitivity: SOH at end of first life, second-life efficiency, grid CO2

ALL NUMBERS IN `PARAMS` ARE HYPOTHETICAL TEACHING VALUES, NOT LITERATURE DATA.
Replace them (or link real background processes) before drawing conclusions.

Functional unit (identical for both scenarios)
----------------------------------------------
"End-of-life management of one EV battery (60 kWh nominal, SOH = soh)
 AND delivery of E_sl kWh from stationary storage."

  Scenario A (Second life): collection -> testing & repurposing ->
      stationary operation until SOH = soh_eol2 -> recycling.
  Scenario B (Direct recycling): collection -> recycling now, and the same
      storage service E_sl is supplied by a NEW stationary battery
      (system expansion), charged only for the share of its lifetime
      throughput that E_sl uses.

Charging electricity is the same in both scenarios, so only the
round-trip LOSSES are counted. Recycling credits (avoided primary
materials) use negative inputs, i.e. system expansion / substitution.

Usage
-----
  pip install olca-ipc
  python sl_vs_recycling_openlca.py --dry-run     # no openLCA needed
  # openLCA: open a database, then Tools > Developer tools > IPC Server > Start
  python sl_vs_recycling_openlca.py --port 8080

The script only creates or overwrites its own objects (fixed IDs), so you
can run it repeatedly against the same database.
"""

from __future__ import annotations

import argparse
import csv
import math
import re
import sys
import uuid
from pathlib import Path

# --------------------------------------------------------------------------
# CONFIGURATION
# --------------------------------------------------------------------------

# Preferred LCIA method (first match wins; exact name, else the shortest
# name containing it, case-insensitive).
METHOD_PREFERENCES = ["IPCC 2021", "IPCC 2013", "EF v3.1", "EF 3.1",
                      "EF v3.0", "EF 3.0", "CML"]
# Climate-change category inside that method (substring, case-insensitive).
# CATEGORY_EXCLUDE is checked with "(...)" removed, so "total (excl. biogenic
# CO2)" is kept while "biogenic (excl. CO2)" is dropped; "total" is preferred.
# HORIZON_EXCLUDE is checked on the full name.
CATEGORY_KEYWORDS = ["gwp 100", "gwp100", "climate change", "global warming"]
CATEGORY_EXCLUDE = ["biogenic", "land use", "luluc", "fossil", "aircraft",
                    "removals"]
HORIZON_EXCLUDE = ["gwp20", "gwp 20", "20a", "gwp500", "gwp 500", "500a",
                   "gtp", "slcf"]

# Optional: link a REAL electricity process from a free database you have
# imported (e.g. ProBas+, NEEDS, ELCD). Put part of the process name here,
# e.g. "electricity, low voltage" or "Strom". None = use the parametric proxy.
ELECTRICITY_PROCESS_SEARCH: str | None = None

CATEGORY_ROOT = "Teaching/EV battery - SL vs Recycling"
ID_NAMESPACE = uuid.UUID("6f1c8a52-3f0e-4c4e-9d0b-8f2a0c1e5b77")

# --------------------------------------------------------------------------
# PARAMETERS (global parameters in openLCA)  -- hypothetical values
# --------------------------------------------------------------------------

PARAMS = {
    # battery & degradation
    "soh":          (0.80,  "SOH at end of first life [-]"),
    "soh_eol2":     (0.60,  "SOH at end of second life [-]"),
    "cap_nom":      (60.0,  "Nominal capacity [kWh]"),
    "m_batt":       (400.0, "Pack mass [kg]"),
    "fade":         (1e-4,  "Capacity fade per full cycle in 2nd life [-/cycle]"),
    "dod":          (0.80,  "Depth of discharge in stationary use [-]"),
    "reject":       (0.10,  "Share of modules rejected at testing [-]"),
    "eff_sl":       (0.90,  "Round-trip efficiency, 2nd-life battery [-]"),
    # substitute new stationary battery (scenario B)
    "gwp_new":      (70.0,  "Production GWP of new stationary battery [kg CO2e/kWh cap]"),
    "cycles_new":   (6000., "Lifetime full cycles of new stationary battery [-]"),
    "soh_avg_new":  (0.90,  "Average SOH of new battery over life [-]"),
    "eff_new":      (0.92,  "Round-trip efficiency, new battery [-]"),
    # repurposing
    "e_test":       (50.0,  "Electricity for testing/diagnostics [kWh/battery]"),
    "m_repurp":     (30.0,  "New BMS, housing, cabling [kg/battery]"),
    "ef_repurp":    (8.0,   "GWP of repurposing materials [kg CO2e/kg]"),
    # recycling (hydrometallurgical)
    "e_rec":        (2.0,   "Electricity for recycling [kWh/kg battery]"),
    "ef_rec_dir":   (1.0,   "Direct + chemicals GWP of recycling [kg CO2e/kg battery]"),
    "rec_credit":   (4.0,   "Avoided primary material GWP [kg CO2e/kg battery]"),
    # background proxies
    "ef_grid":      (0.35,  "Grid electricity GWP [kg CO2e/kWh]"),
    "ef_truck":     (0.10,  "Lorry transport GWP [kg CO2e/tkm]"),
    "dist_coll":    (500.0, "Distance to repurposing site [km]"),
    "dist_rec":     (500.0, "Distance to recycler [km]"),
}

# Dependent (calculated) global parameters, evaluated in order.
DERIVED = {
    "n_cyc_sl":   ("(soh - soh_eol2) / fade",
                   "Full cycles in second life [-]"),
    "cap_avg_sl": ("cap_nom * (1 - reject) * (soh + soh_eol2) / 2",
                   "Average usable capacity in second life [kWh]"),
    "E_sl":       ("n_cyc_sl * cap_avg_sl * dod",
                   "Energy delivered in second life = storage service [kWh]"),
    "cap_new_eq": ("E_sl / (cycles_new * dod * soh_avg_new)",
                   "New-battery capacity equivalent to E_sl [kWh cap]"),
}

# --------------------------------------------------------------------------
# PROCESS GRAPH
# Each process makes 1 unit of its own product flow.
# inputs: list of (provider process key, amount formula)
# co2:    direct fossil CO2 emission per unit output (formula) or None
# --------------------------------------------------------------------------

# (flow property names, unit): the first name found wins. openLCA reference
# data and ecoinvent databases use different property names.
ITEM = (("Number of items", "Number"), None)          # None -> reference unit
KWH = (("Energy",), "kWh")
KG = (("Mass",), "kg")
TKM = (("Goods transport (mass*distance)", "Mass transport"), "t*km")

PROCESSES = {
    # ---- background proxies (replace with database processes if you can)
    "elec": dict(group="Background proxies", unit=KWH,
                 name="PROXY electricity, grid mix",
                 co2="ef_grid", inputs=[]),
    "truck": dict(group="Background proxies", unit=TKM,
                  name="PROXY transport, lorry",
                  co2="ef_truck", inputs=[]),
    "repurp_mat": dict(group="Background proxies", unit=KG,
                       name="PROXY repurposing materials (BMS, housing, cabling)",
                       co2="ef_repurp", inputs=[]),
    "new_batt": dict(group="Background proxies", unit=KWH,
                     name="PROXY new stationary Li-ion battery, per kWh capacity",
                     co2="gwp_new", inputs=[]),
    "primary_mat": dict(group="Background proxies", unit=KG,
                        name="PROXY primary battery materials (avoided by recovery)",
                        co2="rec_credit", inputs=[]),

    # ---- shared foreground
    "recycling": dict(group="Foreground", unit=KG,
                      name="Hydrometallurgical recycling, per kg battery",
                      co2="ef_rec_dir",
                      inputs=[("elec", "e_rec"),
                              ("primary_mat", "-1")]),   # credit

    # ---- Scenario A stages
    "A1": dict(group="Scenario A - Second life", unit=ITEM,
               name="A1 Collection and transport to repurposing",
               co2=None, inputs=[("truck", "m_batt * dist_coll / 1000")]),
    "A2": dict(group="Scenario A - Second life", unit=ITEM,
               name="A2 Testing and repurposing (incl. rejected modules)",
               co2=None, inputs=[("elec", "e_test"),
                                 ("repurp_mat", "m_repurp"),
                                 ("recycling", "reject * m_batt")]),
    "A3": dict(group="Scenario A - Second life", unit=ITEM,
               name="A3 Second-life operation (round-trip losses)",
               co2=None, inputs=[("elec", "E_sl * (1 / eff_sl - 1)")]),
    "A4": dict(group="Scenario A - Second life", unit=ITEM,
               name="A4 Transport and recycling after second life",
               co2=None, inputs=[("truck", "(1 - reject) * m_batt * dist_rec / 1000"),
                                 ("recycling", "(1 - reject) * m_batt")]),
    "FU_A": dict(group="Scenario A - Second life", unit=ITEM,
                 name="Scenario A - Second life (FU)",
                 co2=None, inputs=[("A1", "1"), ("A2", "1"),
                                   ("A3", "1"), ("A4", "1")]),

    # ---- Scenario B stages
    "B1": dict(group="Scenario B - Direct recycling", unit=ITEM,
               name="B1 Collection and transport to recycler",
               co2=None, inputs=[("truck", "m_batt * dist_rec / 1000")]),
    "B2": dict(group="Scenario B - Direct recycling", unit=ITEM,
               name="B2 Recycling now",
               co2=None, inputs=[("recycling", "m_batt")]),
    "B3": dict(group="Scenario B - Direct recycling", unit=ITEM,
               name="B3 Substitute new stationary battery (share of life)",
               co2=None, inputs=[("new_batt", "cap_new_eq")]),
    "B4": dict(group="Scenario B - Direct recycling", unit=ITEM,
               name="B4 Operation losses of substitute battery",
               co2=None, inputs=[("elec", "E_sl * (1 / eff_new - 1)")]),
    "FU_B": dict(group="Scenario B - Direct recycling", unit=ITEM,
                 name="Scenario B - Direct recycling (FU)",
                 co2=None, inputs=[("B1", "1"), ("B2", "1"),
                                   ("B3", "1"), ("B4", "1")]),
}

SCENARIOS = {"A": "FU_A", "B": "FU_B"}

# One-at-a-time sensitivity: parameter -> values
SENSITIVITY = {
    "soh":     [0.65, 0.70, 0.75, 0.80, 0.85, 0.90],
    "eff_sl":  [0.85, 0.88, 0.90, 0.92, 0.95],
    "ef_grid": [0.05, 0.20, 0.35, 0.50, 0.70],
}

OUT_DIR = Path("results_sl_vs_rec")

# --------------------------------------------------------------------------
# PURE-PYTHON MIRROR (same formulas) -> dry run and cross-check of openLCA
# --------------------------------------------------------------------------


def eval_params(overrides: dict | None = None) -> dict:
    env = {k: v for k, (v, _) in PARAMS.items()}
    env.update(overrides or {})
    for name, (formula, _) in DERIVED.items():
        env[name] = eval(formula, {"__builtins__": {}}, env)
    return env


def analytic(overrides: dict | None = None) -> dict:
    """Per-unit GWP of every process and stage contributions per scenario."""
    env = eval_params(overrides)
    cache: dict[str, float] = {}

    def gwp(key: str) -> float:
        if key not in cache:
            p = PROCESSES[key]
            total = eval(p["co2"], {"__builtins__": {}}, env) if p["co2"] else 0.0
            for prov, f in p["inputs"]:
                total += eval(f, {"__builtins__": {}}, env) * gwp(prov)
            cache[key] = total
        return cache[key]

    out = {}
    for sc, fu in SCENARIOS.items():
        stages = {PROCESSES[k]["name"]: eval(f, {}, env) * gwp(k)
                  for k, f in PROCESSES[fu]["inputs"]}
        out[sc] = dict(total=gwp(fu), stages=stages)
    out["env"] = env
    return out


def break_even(param: str, lo: float, hi: float) -> float | None:
    """Bisection for GWP_A == GWP_B on one parameter (analytic mirror)."""
    def d(x):
        r = analytic({param: x})
        return r["A"]["total"] - r["B"]["total"]
    if d(lo) * d(hi) > 0:
        return None
    for _ in range(60):
        mid = (lo + hi) / 2
        if d(lo) * d(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def check_sensitivity_values():
    for x in SENSITIVITY.get("soh", []):
        if x <= PARAMS["soh_eol2"][0]:
            sys.exit(f"SOH value {x} <= soh_eol2: no second life possible.")


def dry_run():
    base = analytic()
    env = base["env"]
    print("\nDRY RUN (pure Python, same formulas as the openLCA model)\n")
    for k in DERIVED:
        print(f"  {k:<11}= {env[k]:,.1f}   ({DERIVED[k][1]})")
    for sc in SCENARIOS:
        print(f"\nScenario {sc}: {base[sc]['total']:,.0f} kg CO2e")
        for name, v in base[sc]["stages"].items():
            print(f"   {name:<55}{v:>10,.0f}")
    print("\nSensitivity (A - B < 0 -> second life better)")
    for p, vals in SENSITIVITY.items():
        for x in vals:
            r = analytic({p: x})
            dlt = r["A"]["total"] - r["B"]["total"]
            print(f"  {p:<8}={x:<6} A={r['A']['total']:>8,.0f}  "
                  f"B={r['B']['total']:>8,.0f}  A-B={dlt:>8,.0f}")
    be = break_even("soh", PARAMS["soh_eol2"][0] + 1e-3, 1.0)
    print(f"\nBreak-even SOH (other parameters at baseline): "
          f"{be:.3f}" if be else "\nNo break-even SOH in range.")

# --------------------------------------------------------------------------
# openLCA PART
# --------------------------------------------------------------------------


def uid(key: str) -> str:
    return str(uuid.uuid5(ID_NAMESPACE, key))


class Builder:
    def __init__(self, client, o):
        self.c, self.o = client, o
        self._units: dict = {}

    # ---- lookups ----------------------------------------------------------
    def unit(self, spec):
        """(flow property names, unit name|None) -> (prop Ref, unit Ref)."""
        if spec in self._units:
            return self._units[spec]
        o = self.o
        prop_names, unit_name = spec
        by_name = {d.name: d for d in self.c.get_descriptors(o.FlowProperty)}
        d = next((by_name[n] for n in prop_names if n in by_name), None)
        if d is None:
            sys.exit(f"Flow property {' / '.join(prop_names)} not found. Create "
                     "the database with 'Complete reference data'.")
        prop = self.c.get(o.FlowProperty, d.id)
        group = self.c.get(o.UnitGroup, prop.unit_group.id)
        unit = next((u for u in group.units
                     if (u.is_ref_unit if unit_name is None else u.name == unit_name)),
                    None)
        if unit is None:
            sys.exit(f"Unit '{unit_name}' not found in '{group.name}'.")
        ref = (prop.to_ref(), o.Ref(id=unit.id, name=unit.name, ref_type=o.RefType.Unit))
        self._units[spec] = ref
        return ref

    def method_and_category(self):
        o = self.o
        methods = self.c.get_descriptors(o.ImpactMethod)
        if not methods:
            sys.exit("No LCIA methods in this database. Import the free "
                     "'openLCA LCIA methods' package from openLCA Nexus.")
        method = None
        for pref in METHOD_PREFERENCES:
            hits = [m for m in methods if pref.lower() in (m.name or "").lower()]
            if hits:
                method = next((m for m in hits if m.name.lower() == pref.lower()),
                              min(hits, key=lambda m: len(m.name)))
                break
        if method is None:
            print("Available methods:", *[m.name for m in methods], sep="\n  ")
            sys.exit("No preferred method found; edit METHOD_PREFERENCES.")
        full = self.c.get(o.ImpactMethod, method.id)
        def bare(c):
            return re.sub(r"\([^)]*\)", "", c.name.lower())
        cands = [c for c in full.impact_categories
                 if any(k in c.name.lower() for k in CATEGORY_KEYWORDS)
                 and not any(x in bare(c) for x in CATEGORY_EXCLUDE)
                 and not any(x in c.name.lower() for x in HORIZON_EXCLUDE)]
        if not cands:
            print("Categories:", *[c.name for c in full.impact_categories], sep="\n  ")
            sys.exit("No climate-change category found; edit CATEGORY_KEYWORDS.")
        cat = sorted(cands, key=lambda c: ("total" not in bare(c), len(c.name)))[0]
        print(f"LCIA method : {full.name}\nCategory    : {cat.name}")
        return full.to_ref(), cat

    def co2_flow(self, category_ref):
        """Pick 'Carbon dioxide, fossil' that the chosen category characterises."""
        cat = self.c.get(self.o.ImpactCategory, category_ref.id)
        hits = [f for f in cat.impact_factors
                if f.flow and (f.flow.name or "").lower() == "carbon dioxide, fossil"]
        if not hits:
            sys.exit("'Carbon dioxide, fossil' is not characterised in this category.")

        def score(f):
            c = (f.flow.category or "").lower()
            return ("air" in c) * 2 + ("unspecified" in c)
        best = max(hits, key=score)
        print(f"CO2 flow    : {best.flow.name} [{best.flow.category}] CF={best.value}")
        return best.flow

    def external_electricity(self):
        """Optional: real electricity process from an imported free database."""
        if not ELECTRICITY_PROCESS_SEARCH:
            return None
        o = self.o
        hits = [p for p in self.c.get_descriptors(o.Process)
                if ELECTRICITY_PROCESS_SEARCH.lower() in (p.name or "").lower()]
        if not hits:
            print(f"! No process matches '{ELECTRICITY_PROCESS_SEARCH}', using proxy.")
            return None
        proc = self.c.get(o.Process, hits[0].id)
        qref = next(e for e in proc.exchanges if e.is_quantitative_reference)
        flow = self.c.get(o.Flow, qref.flow.id)
        prop_ids = {fp.flow_property.id for fp in flow.flow_properties}
        energy_prop, kwh = self.unit(KWH)
        if energy_prop.id not in prop_ids:
            print(f"! '{proc.name}' is not measured in energy, using proxy.")
            return None
        print(f"Electricity : linked to '{proc.name}' ({len(hits)} matches)")
        return dict(process=proc.to_ref(), flow=flow.to_ref())

    # ---- build ------------------------------------------------------------
    def build(self, co2_ref):
        o = self.o
        env = eval_params()

        # global parameters
        for name, (val, desc) in PARAMS.items():
            p = o.new_parameter(name, val)
            p.id, p.description = uid("param/" + name), desc
            self.c.put(p)
        for name, (formula, desc) in DERIVED.items():
            p = o.new_parameter(name, formula)
            p.id, p.description = uid("param/" + name), desc
            p.value = env[name]
            self.c.put(p)

        ext_elec = self.external_electricity()
        kg_prop, kg = self.unit(KG)

        # product flows
        refs = {}
        for key, p in PROCESSES.items():
            if key == "elec" and ext_elec:
                refs[key] = ext_elec
                continue
            prop, _ = self.unit(p["unit"])
            flow = o.new_product(p["name"].replace("PROXY ", ""), prop)
            flow.id = uid("flow/" + key)
            flow.category = f"{CATEGORY_ROOT}/{p['group']}"
            self.c.put(flow)
            refs[key] = dict(flow=flow.to_ref(),
                             process=o.Ref(id=uid("proc/" + key), name=p["name"],
                                           ref_type=o.RefType.Process))

        # processes (providers first is not required: links use default_provider)
        for key, p in PROCESSES.items():
            if key == "elec" and ext_elec:
                continue
            proc = o.new_process(p["name"])
            proc.id = uid("proc/" + key)
            proc.category = f"{CATEGORY_ROOT}/{p['group']}"
            proc.description = "Hypothetical teaching data. See script header."
            prop, unit = self.unit(p["unit"])
            out = o.new_output(proc, refs[key]["flow"], 1.0, unit)
            out.flow_property, out.is_quantitative_reference = prop, True
            if p["co2"]:
                ex = o.new_output(proc, co2_ref, p["co2"], kg)
                ex.flow_property = kg_prop
                ex.amount = eval(p["co2"], {}, env)
            for prov, formula in p["inputs"]:
                prov_unit = KWH if (prov == "elec" and ext_elec) else PROCESSES[prov]["unit"]
                pprop, punit = self.unit(prov_unit)
                ex = o.new_input(proc, refs[prov]["flow"], formula, punit)
                ex.flow_property = pprop
                ex.amount = eval(formula, {}, env)
                ex.default_provider = refs[prov]["process"]
            self.c.put(proc)
        print(f"Built {len(PROCESSES)} processes and "
              f"{len(PARAMS) + len(DERIVED)} global parameters.")

    def product_systems(self):
        o = self.o
        names = {PROCESSES[k]["name"] for k in SCENARIOS.values()}
        for d in self.c.get_descriptors(o.ProductSystem):
            if d.name in names:
                self.c.delete(d)
        systems = {}
        cfg = o.LinkingConfig(prefer_unit_processes=True,
                              provider_linking=o.ProviderLinking.PREFER_DEFAULTS)
        for sc, key in SCENARIOS.items():
            ref = self.c.create_product_system(
                o.Ref(id=uid("proc/" + key), ref_type=o.RefType.Process), cfg)
            if ref is None:
                sys.exit(f"Could not create product system for scenario {sc}.")
            systems[sc] = ref
            print(f"Product system {sc}: {PROCESSES[key]['name']}")
        return systems


def calculate(client, o, system, method, cat, overrides=None, detail=False):
    setup = o.CalculationSetup(
        target=system, impact_method=method, amount=1.0,
        parameters=[o.ParameterRedef(name=k, value=v)
                    for k, v in (overrides or {}).items()])
    res = client.calculate(setup)
    state = res.wait_until_ready()
    if state.error:
        sys.exit(f"Calculation failed: {state.error}")
    try:
        total = next((i.amount for i in res.get_total_impacts()
                      if i.impact_category.id == cat.id), None)
        if total is None:
            sys.exit("Category missing from results.")
        if not detail:
            return total, None, None
        # stage contributions: children of the root in the upstream tree
        nodes = res.get_upstream_impacts_of(cat, [])
        demand = res.get_demand().tech_flow
        if len(nodes) == 1 and nodes[0].tech_flow.provider.id == demand.provider.id:
            nodes = res.get_upstream_impacts_of(cat, [nodes[0].tech_flow])
        stages = {n.tech_flow.provider.name: n.result for n in nodes}
        # direct contributions of every process (hotspots)
        direct = sorted(((v.tech_flow.provider.name, v.amount)
                         for v in res.get_impact_contributions_of(cat)),
                        key=lambda t: -abs(t[1]))
        return total, stages, direct
    finally:
        res.dispose()


def run_openlca(port: int):
    try:
        import olca_ipc as ipc
        import olca_schema as o
    except ImportError:
        sys.exit("pip install olca-ipc")
    check_sensitivity_values()
    client = ipc.Client(port)
    b = Builder(client, o)
    method, cat = b.method_and_category()
    b.build(b.co2_flow(cat))
    systems = b.product_systems()
    OUT_DIR.mkdir(exist_ok=True)

    # baseline + hotspots
    expected = analytic()
    rows = []
    print("\n=== Baseline (GWP100, kg CO2e per FU) ===")
    for sc, ps in systems.items():
        total, stages, direct = calculate(client, o, ps, method, cat, detail=True)
        exp = expected[sc]["total"]
        flag = "" if ELECTRICITY_PROCESS_SEARCH or math.isclose(
            total, exp, rel_tol=0.01, abs_tol=1) else "   <-- differs from Python mirror!"
        print(f"\nScenario {sc}: {total:,.1f}  (Python mirror {exp:,.1f}){flag}")
        print("  Stages:")
        for name, v in stages.items():
            print(f"    {name:<55}{v:>10,.1f}")
            rows.append(("stage", sc, name, v))
        print("  Direct contributions (top 6):")
        for name, v in direct[:6]:
            print(f"    {name:<55}{v:>10,.1f}")
        for name, v in direct:
            rows.append(("process", sc, name, v))
    with open(OUT_DIR / "baseline_contributions.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["level", "scenario", "name", "kg_CO2e"])
        w.writerows(rows)

    # sensitivity
    print("\n=== Sensitivity (one at a time; A-B < 0 -> second life better) ===")
    srows = []
    for p, vals in SENSITIVITY.items():
        for x in vals:
            a, _, _ = calculate(client, o, systems["A"], method, cat, {p: x})
            bb, _, _ = calculate(client, o, systems["B"], method, cat, {p: x})
            env = eval_params({p: x})
            srows.append((p, x, a, bb, a - bb, env["E_sl"]))
            print(f"  {p:<8}={x:<6} A={a:>9,.0f}  B={bb:>9,.0f}  "
                  f"A-B={a - bb:>8,.0f}  E_sl={env['E_sl']:>8,.0f} kWh")
    with open(OUT_DIR / "sensitivity.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["parameter", "value", "GWP_A", "GWP_B", "A_minus_B", "E_sl_kWh"])
        w.writerows(srows)

    be = break_even("soh", PARAMS["soh_eol2"][0] + 1e-3, 1.0)
    if be:
        print(f"\nBreak-even SOH (Python mirror, baseline otherwise): {be:.3f}")
    print(f"\nCSV files written to {OUT_DIR.resolve()}")
    print("In openLCA: refresh the navigation (F5) to see the new folders.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", type=int, default=8080, help="openLCA IPC port")
    ap.add_argument("--dry-run", action="store_true",
                    help="compute with the Python mirror only (no openLCA)")
    args = ap.parse_args()
    dry_run() if args.dry_run else run_openlca(args.port)
