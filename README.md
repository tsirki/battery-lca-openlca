# Battery LCA with openLCA: teaching models

Two LCA models for teaching, built for **openLCA 2.x + ecoinvent**:

1. **`second_life/`**: Second life vs direct recycling of an EV battery at end of first life (SOH-dependent).
2. **`cell_lci/`**: End-to-end, cradle-to-gate LCI of battery cells: **NCA, NMC532, NMC622, NMC811, NMC900, LFP, Na-ion (NaNFM442) and LMFP**, in high-energy (HE) and high-power (HP) designs.

Background notes and the research behind both models are in `docs/`.

```
second_life/sl_vs_recycling_openlca.py   builds and runs the SL-vs-recycling model in openLCA (olca-ipc)
cell_lci/data/LCI_degen2025_openLCA.csv  572-row LCI per 1 kWh_cell, with ecoinvent 3.10 providers
cell_lci/data/degen2025_bom_per_kWh_cell.csv  BOM transcribed from Degen et al. (2025), Fig. 3
cell_lci/tools/build_lci.py              regenerates the LCI CSV from Degen's Supplement S2 (Excel)
cell_lci/tools/lmfp_design.py            Degen's electrode-design model in Python, applied to LMFP
cell_lci/tools/validate.py               recomputes GWP from the CSV and compares it with Degen
docs/                                    research notes, verification, openLCA modelling guide
```

## 1. Second life vs recycling

```bash
pip install olca-ipc
python second_life/sl_vs_recycling_openlca.py --dry-run     # no openLCA needed
# openLCA: open a database, then Tools > Developer tools > IPC Server > Start (port 8080)
python second_life/sl_vs_recycling_openlca.py --port 8080
```

- Same functional unit for both scenarios: end-of-life management of one 60 kWh EV battery **plus** delivery of `E_sl` kWh of stationary storage.
- The direct-recycling scenario covers the same storage service with a share of a new stationary battery (system expansion).
- Global parameters (SOH, efficiency, grid CO₂, …) drive the model. The script runs one-at-a-time sensitivity and cross-checks openLCA against a pure-Python version of the same formulas.
- **All numbers are hypothetical teaching values.** The background uses parametric proxies; you can link real electricity via `ELECTRICITY_PROCESS_SEARCH`.

## 2. Cell LCI (Degen et al. 2025 + LMFP)

- The LCI for NCA–NMC900, LFP and NaNFM442 is generated **directly from Degen et al. (2025), Supplement S2**, with no retyping.
- `validate.py` reproduces Degen's published GWP for all **14 cells within ±0.0%** (ecoinvent 3.10, ReCiPe 2016 H).
- **LMFP (LiMn₀.₆Fe₀.₄PO₄) is not in Degen.** It is built with Degen's own electrode-design rules. `lmfp_design.py` first rebuilds Degen's LFP and NMC811 BOMs (max. deviation 0.1%) and then applies them with the assumptions listed at the top of that file (3.70 V, 150 mAh/g, 3.75 g/cm³). **Treat LMFP as a model estimate.** The Mn₃O₄ provider factor is a placeholder.

```bash
cd cell_lci/tools
python validate.py ../data/LCI_degen2025_openLCA.csv
python lmfp_design.py                       # design-model self-test + LMFP BOM
python build_lci.py <path/to/jiec13594-sup-0002-suppmat.xlsx> ../data/LCI_degen2025_openLCA.csv
```

| Cell (HE) | GWP kg CO₂e/kWh_cell |
|---|---|
| NMC532 | 84.0 |
| NMC622 | 83.3 |
| NaNFM442 | 74.8 |
| NMC811 | 65.5 |
| NCA | 62.3 |
| LFP | 59.3 |
| NMC900 | 56.8 |
| LMFP *(own model)* | 54.7 |

See [`docs/cell_lci_openlca_guide.md`](docs/cell_lci_openlca_guide.md) for how to build this in openLCA.

## Sources and licence

- Degen, F., Mitterfellner, M., Kampker, A. (2025). *Comparative life cycle assessment of lithium-ion, sodium-ion, and solid-state battery cells for electric vehicles.* J. Ind. Ecol. 29:113–128. https://doi.org/10.1111/jiec.13594. Published under **CC BY-NC-ND 4.0**. The LCI here is derived from its supplementary data, so keep this repository **private / non-commercial** and cite the paper. The supplementary files themselves are not included; download them from the journal.
- Peiseler, L. et al. (2024). *Carbon footprint distributions of lithium-ion batteries and their materials.* Nat. Commun. 15:10301. https://doi.org/10.1038/s41467-024-54634-y
- Dai, Q. et al. (2019). *Life Cycle Analysis of Lithium-Ion Batteries for Automotive Applications.* Batteries 5:48. https://doi.org/10.3390/batteries5020048
- Zhang, Y. et al. (2026). *Carbon footprint and carbon-related costs of LFP and NMC811 traction battery packs in China.* Int. J. LCA 31:178. https://doi.org/10.1007/s11367-026-02749-3
- ecoinvent 3.10 dataset names are those used by Degen. You need your own ecoinvent licence.
