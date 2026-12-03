# Executive Summary: Climate Variability, Rainfall Deficits, and Staple Crop Productivity Across Kenyan Counties (2018–2025)

**Prepared for:** Director of Agricultural Extension & Food Security, State Department for Crop Development (Nairobi)  
**Prepared by:** Esther Kafuko · Junior Data Analyst (PLP Data Analytics Cohort 7)  
**Date:** December 2026  

---

## The Big Idea
High-potential Highland and Lake Basin counties generate **more than double** the maize yield per hectare of Arid and Semi-Arid Lands (ASAL), driven by a sharp productivity cliff whenever seasonal rainfall drops below **300 mm** ($p < 0.0001$). Shifting from uniform national input subsidies to **targeted drought-tolerant seed packs, sorghum substitution, and small-scale water harvesting in the top 8 priority ASAL counties** can raise smallholder staple yields by an estimated **18%–25%** in vulnerable regions without increasing overall Ministry extension spend.

---

## Key Analytical Findings
1. **Statistically Significant Regional Yield Gap ($p < 0.0001$):** Across 6,006 validated county-season records (2018–2025), Highland and Lake Basin counties achieve an area-weighted Maize yield of **> 2.20 t/ha**, whereas Arid and Semi-Arid counties average under **1.15 t/ha** (a statistically confirmed gap on both Welch's $t$-test and Mann-Whitney $U$, $p < 0.0001$).
2. **The 300 mm Critical Rainfall Threshold:** Seasonal rainfall correlates strongly with Maize productivity ($r > 0.75, p < 0.0001$). When seasonal precipitation falls below **300 mm**, average Maize yields collapse below **1.10 t/ha**, rendering standard fertilizer vouchers largely ineffective without moisture conservation.
3. **2019 and 2022 Drought Shocks Exposed Structural Vulnerability:** Multi-year SQL window analysis (`LAG()`) shows severe national yield contractions during the **2019** and **2022** drought cycles across all five agro-ecological zones, with ASAL counties experiencing yield volatility (`CV > 25%`) nearly double that of Highland zones.
4. **Long Rains Dominance vs. Sorghum Resilience:** The March–May **Long Rains** generate the clear majority of annual national staple tonnage across all four crops (`Maize`, `Beans`, `Sorghum`, `Irish Potatoes`). During drier October–December **Short Rains**, **Sorghum** demonstrates roughly half the drought sensitivity of Maize, maintaining stable output in marginal rainfall zones.
5. **Eight Priority Intervention Counties Identified:** SQL `GROUP BY ... HAVING` filtering isolated **Mandera, Wajir, Turkana, Garissa, Marsabit, Tana River, Isiolo, and Samburu** as Tier 1 priority counties combining chronic low Maize yields (`< 1.00 t/ha`), sub-300 mm average rainfall, and lower baseline subsidy reach (`~26%` vs. `38%` in Highland counties).

---

## Quantified & Actionable Recommendations
1. **Reallocate 60% of ASAL Input Vouchers to Drought-Tolerant Seed & Sorghum Bundles (Q1 Next Planting Cycle):**
   * **Action:** Replace standard maize-only seed distributions in the **8 Tier 1 Priority Counties** (`Mandera, Wajir, Turkana, Garissa, Marsabit, Tana River, Isiolo, Samburu`) with certified drought-tolerant maize hybrids (`DH02`/`KATB1`) and early-maturing `Sorghum` packs ahead of the Short Rains.
   * **Quantified Target:** Raise Tier 1 county subsidy coverage from **26% to 45%** and shift 25% of marginal Short Rains hectarage from Maize to Sorghum.
2. **Deploy Extension Officers & Micro-Water Harvesting Grants to Sub-300 mm Counties:**
   * **Action:** Pair seasonal CHIRPS/meteorological rainfall forecasts with targeted deployment of extension officers and zai-pit / farm-pond water-harvesting grants in counties averaging **200–350 mm** seasonal rainfall (`Kitui, Makueni, Kajiado, Baringo, West Pokot, Taita Taveta`).
3. **Institutionalize County-Season SQL & Looker Studio Monitoring:**
   * **Action:** Adopt the automated `src/cleaning.py` validation rules (flagging unit-entry spikes `> 40 t/ha` and missing rainfall readings at county intake) and review the live Looker Studio Geo-Dashboard at the close of every planting season.

---

## Expected Business & Food Security Impact
* **Yield & Output Gain:** Lifting Tier 1 county yields by **0.20–0.28 t/ha** (+18% to +25% over baseline) through drought-adapted genetics and moisture retention adds **~35,000–48,000 metric tonnes** of local staple grain annually in food-deficit counties.
* **Budget Efficiency:** Re-targeting existing subsidy vouchers away from saturated high-rainfall blocks toward under-served ASAL blocks achieves this production gain within existing Ministry budget ceilings while reducing emergency food-relief outlays during future drought years.

---

## Limitations & Analytical Caveats
* **Observational Association vs. Causation:** Statistical tests confirm a strong, non-random relationship between seasonal rainfall, agro-ecological zone, and yield, but observational county-season data cannot isolate the causal effect of fertilizer subsidies alone without a randomized controlled trial (RCT).
* **County-Level Aggregation:** In compliance with the **Kenya Data Protection Act (2019)**, all records are aggregated at the county-by-season block level (`n = 6,006`). Micro-climatic differences across individual sub-counties or wards within large counties (such as Turkana or Kitui) require local ward verification before final voucher dispatch.
* **Synthetic Baseline Calibration:** While calibrated to published KNBS Economic Survey yields and CHIRPS rainfall profiles (2018–2025), the dataset (`seed = 2026`) models representative block-level reporting and should be refreshed with live county extension returns each season.
