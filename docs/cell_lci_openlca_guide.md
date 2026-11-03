# Building the cell LCI in openLCA

## Database and methods
- ecoinvent **3.10 cut-off**, the same version Degen used. With 3.11 the results shift slightly.
- **ReCiPe 2016 Midpoint (H)** to validate against Degen, and **IPCC 2021 GWP100** for teaching. Take both from the ecoinvent LCIA package for openLCA.

## Process structure (per chemistry)

| Process | Reference product | Chemistries |
|---|---|---|
| P1 Precursor co-precipitation | hydroxide precursor (kg) | NCA, NMC, NaNFM442 |
| P2 CAM synthesis (calcination / solid state) | CAM (kg) | all. LFP and LMFP have no P1 |
| P3 Cathode electrode | cathode (kg) | all |
| P4 Anode electrode | anode (kg) | all |
| P5 Cell assembly, formation & aging | **battery cell, 1 kWh** (flow property *Energy*) | all |

- P1 and P2 are identical for HE and HP, because the active material is the same. P3–P5 need a separate version for each configuration.
- All amounts in `LCI_degen2025_openLCA.csv` are per 1 kWh_cell. Heat is already converted to MJ.
- Electricity: `market group for electricity, high voltage (RER)`. Heat: `market group for heat, district or industrial, natural gas (RER)`.
- Add the carbonate-decomposition CO₂ in P2 as the elementary flow `Carbon dioxide, fossil` (air). Degen includes it.
- By-products (Na₂SO₄, NH₃) are cut off, as in Degen: no burden, no credit.

## Global parameters / scenarios
| Parameter | Formula | Effect (Degen S3) |
|---|---|---|
| `nmp_rec` (0 → 0.9) | NMP input `m*(1-nmp_rec)`, electricity `+ m*nmp_rec*2.16` | NMC811 HE 65.5 → 53.2, LFP HE 59.3 → 42.8 (LFP then below NMC900) |
| `grid` | two electricity inputs (RER, CN) weighted by share | Degen assumes European production for **all** steps |
| `ni_adder`, `li_adder` | extra CO₂ = amount × (literature CF − ecoinvent CF) | tests the Peiseler (2024) finding on laterite Ni and spodumene Li |
| `config` | HE / HP parameter sets | HP is 10–20% higher than HE |

## Validation targets (ReCiPe 2016 H, kg CO₂e/kWh_cell)
NCA 62.3 / 68.7 · NMC532 84.0 / 92.2 · NMC622 83.3 / 91.2 · NMC811 65.5 / 72.2 · NMC900 56.8 / 62.7 · LFP 59.3 / 70.2 · NaNFM442 74.8 / 86.9 (HE / HP).
External cross-checks: Peiseler (2024) 5th/50th/95th percentiles: NMC811 59/74/115, LFP 54/62/69.

## Findings in Degen's supplementary data (critical notes)
1. **Casing:** only `sheet rolling, steel` is counted, not the steel itself. Cell capacity for the casing is computed from the *anode* areal capacity (× N/P 1.1), which lowers casing mass per kWh by 10%. Both are reproduced here for consistency (`DEGEN_CASE_USES_NP` in `lmfp_design.py`).
2. **O₂** for calcination carries no burden.
3. **NH₄OH:** its full mass is mapped to anhydrous ammonia, a small overestimate.
4. **NMP:** 100% consumed in the base case. It is the largest single contributor (22% NMC811 HE, 32% LFP HE).
5. **Proxies:** PVDF → polyvinylfluoride; SiO → metallurgical silicon; hard carbon → activated carbon; NaPF₆ electrolyte → Li-ion electrolyte.
6. **Text typos in S1/S2** that do not affect the numbers: the LFP equation shows (NH₄)₂SO₄ but the LCI uses DAP; the Summary sheet says "NMC822" instead of NMC811.

## Na-ion (NaNFM442)
- It is higher than LFP because it contains Ni (0.52 kg/kWh) and has low voltage (3.0 V) and capacity (135 mAh/g). That means 4.8 m²/kWh of electrode, so more NMP, more passive materials and more factory energy.
- Advantage: Al foil on both electrodes (no Cu). This matters mainly for toxicity, not GWP.
- Degen models only a Ni-containing layered oxide. Ni-free Na-ion (Prussian white, polyanionic) is **not** represented.

## LMFP (own model)
- Composition LiMn₀.₆Fe₀.₄PO₄, 3.70 V, 150 mAh/g, 3.75 g/cm³. Same solid-state route as Degen's LFP (Li₂CO₃ + Fe₃O₄ + Mn₃O₄ + DAP, 6.35 kWh/kg CAM).
- Sensitivity (HE): 3.8 V / 155 → 52.0. Base → 54.7. 3.6 V / 140 → 59.3 (≈ LFP). 3.7 V / 135 → 59.5.
- The advantage over LFP comes almost entirely from the higher voltage, which means less electrode area per kWh.
- **To do:** find a manganese-oxide dataset in ecoinvent. The Mn₃O₄ GWP in the CSV is a placeholder (MnSO₄ value).

## Teaching messages
- Chemistry alone is not enough. Cell design (HE/HP), Ni/Li sourcing, NMP recovery and the functional unit can change the ranking.
- Cradle-to-gate per kWh_cell is not per kWh delivered over the lifetime. Add cycle life before you compare chemistries for use.
- Zhang et al. (2026) find near-parity at pack level, but they assume equal service life for LFP and NMC811 and use plant data for LFP versus a literature inventory for NMC811.
