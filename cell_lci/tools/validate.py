"""Recompute GWP (ReCiPe 2016 H, ecoinvent 3.10 factors used by Degen) from the LCI CSV
and compare with Degen et al. (2025) S2 results.

Usage: python validate.py ../data/LCI_degen2025_openLCA.csv
"""
import collections
import csv
import sys

REF = {("NCA", "HE"): 62.30, ("NCA", "HP"): 68.69, ("NMC532", "HE"): 83.98, ("NMC532", "HP"): 92.16,
       ("NMC622", "HE"): 83.26, ("NMC622", "HP"): 91.22, ("NMC811", "HE"): 65.54, ("NMC811", "HP"): 72.17,
       ("NMC900", "HE"): 56.78, ("NMC900", "HP"): 62.72, ("LFP", "HE"): 59.30, ("LFP", "HP"): 70.24,
       ("NaNFM442", "HE"): 74.77, ("NaNFM442", "HP"): 86.93}  # LMFP: no reference (own model)

tot = collections.defaultdict(float)
stage = collections.defaultdict(lambda: collections.defaultdict(float))
for r in csv.DictReader(open(sys.argv[1])):
    g = r["Degen_GWP_per_unit_kgCO2e"]
    if r["direction"] in ("input", "emission") and g:
        x = float(r["amount"]) * float(g)
        k = (r["chemistry"], r["config"])
        tot[k] += x
        stage[k][r["process"][:2]] += x

print(f"{'cell':13}{'calc':>7}{'Degen':>7}{'diff':>8}   P1    P2    P3    P4    P5")
for k, t in tot.items():
    d = REF.get(k)
    diff = f"{(t / d - 1) * 100:6.1f}%" if d else "   n/a "
    print(f"{k[0] + ' ' + k[1]:13}{t:7.2f}{(d or float('nan')):7.2f}{diff:>8} "
          + " ".join(f"{stage[k].get(p, 0):5.1f}" for p in ("P1", "P2", "P3", "P4", "P5")))
