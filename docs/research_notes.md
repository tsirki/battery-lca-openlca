# Research notes

## A. Verification of earlier claims against the four papers

| Claim | Evidence | Status |
|---|---|---|
| Degen 2025 covers NMC111 | It covers NCA, NMC532/622/811/900, LFP, plus SIB and SSB. **No NMC111.** Use Dai 2019 for NMC111 | corrected |
| LFP generally has the lowest GWP | Peiseler median LFP 62 vs NMC811 74. Degen LFP 59–70, NMC811 66 (HE) / 72 (HP), NMC900 57 (lowest). LFP is clearly lowest in CED | holds for CED, not always for GWP |
| Stoichiometric metal content per kWh | NMC811 and LFP within ~4% of Degen. NMC532/622 underestimated by 10–15% (Degen uses 154/158 mAh/g) | partly confirmed |
| Cell-production energy | Dai: 170 MJ/kWh = 30 MJ electricity + 140 MJ steam (2 GWh/yr plant, 2017). Degen: cell production is 8–22% of CED. Degen factory model: NMC811 HE 13.3 kWh electricity + 9.4 kWh gas per kWh_cell | updated |
| Ni and Li sourcing dominate over production location | Peiseler: active materials >50% of CF, cell-production electricity ~15%, Cu 7%, Al 5%. Spodumene-based Li ~3× brine | confirmed |
| Pack-level parity | Zhang 2026: manufacturing LFP 138.2 vs NMC811 136.3 kg CO₂e/kWh pack. Life cycle 300.3 vs 293.5. Equal service life assumed | confirmed, with caveats |

## B. Industry trend (secondary sources, verify before using on slides)
- The IEA Global EV Outlook 2026 reports LFP above 55% of global EV battery deployment in 2025 (~50% in 2024). Outside China ~80% of batteries are still Ni-based. NMC cells reach up to 265 Wh/kg, LFP up to 205 Wh/kg.
- Sodium-ion is entering scale-up (up to ~175 Wh/kg). CATL announced mass production of Naxtra by end of 2026.
- LMFP is being commercialised (CATL, BYD, Gotion), and high-voltage mid-Ni NMC is returning.
- A possible storyline: NMC111 → less cobalt (622 → 811 → 900) → LFP comeback (cell-to-pack) → LMFP / Na-ion.

## C. Upstream material ranges (boundaries differ; use as sensitivity ranges)
- Class 1 Ni: ~5–22 kg CO₂e/kg (CarbonChain). Indonesian RKEF → matte → sulfate: ~97 kg/kg Ni. HPAL up to 5× lower (Benchmark).
- Li from spodumene: >3× the emissions of brine-based Li (Benchmark; Peiseler emission curves).
- ecoinvent 3.10 factors used by Degen: NiSO₄ 5.45, CoSO₄ 31.4, LiOH 15.6, Li₂CO₃ 8.1, NMP 9.1 kg CO₂e/kg. Peiseler argues that databases underestimate Li and laterite Ni.

## D. How LCA works in practice (summary of the teaching explainer)
- LCA is accounting: Σ (amount of material/energy × emission factor). The hard part is data quality and the choices made for missing data.
- Steps: goal & scope (functional unit, system boundary) → BOM → LCI (primary vs secondary data) → modelling in software → LCIA → hotspots → documentation and verification.
- Battery Regulation FU: 1 kWh of total energy delivered over the service life. The rules (JRC CFB) fix modelling choices: primary-data requirements, electricity modelling, recycling (CFF), Data Quality Rating.
- Supplier data is the main bottleneck: multi-tier chains, confidentiality, incompatible methods.
- Scalability comes from parametric models. A new cell supplier, plant or chemistry breaks reuse.
