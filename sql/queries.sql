
-- ============================================================================
-- Track C Capstone: Sub-Saharan Africa Agricultural & Climate Analysis (1990-2023)
-- Data Source: Official World Bank Open Data (WDI API, CC BY 4.0)
-- File: sql/queries.sql
-- Author: Esther Kafuko (PLP Data Analytics Cohort 7)
-- Database: SQLite (data/ssa_agri.db)
-- ============================================================================

-- Query 1 (JOIN + Aggregation): Cereal Yield, Production, Rainfall & Fertilizer by Sub-Region
-- Answers: Which Sub-Saharan African sub-regions achieve the highest cereal yields and input intensity?
SELECT
    c.sub_region,
    COUNT(DISTINCT c.country_code) AS country_count,
    ROUND(AVG(a.yield_t_ha), 2) AS avg_yield_t_ha,
    ROUND(SUM(a.cereal_prod_tonnes), 0) AS total_cereal_tonnes,
    ROUND(AVG(a.annual_precip_mm), 1) AS avg_annual_precip_mm,
    ROUND(AVG(a.fertilizer_kg_ha), 1) AS avg_fertilizer_kg_ha
FROM agri_indicators a
JOIN countries c ON a.country_code = c.country_code
GROUP BY c.sub_region
ORDER BY avg_yield_t_ha DESC;


-- Query 2 (JOIN + GROUP BY + HAVING): Priority Low-Yield Countries in East & West Africa
-- Answers: Which countries have at least 20 years of observations and an average cereal yield below 1.20 t/ha?
SELECT
    c.country_name,
    c.sub_region,
    c.income_group,
    COUNT(a.record_id) AS years_observed,
    ROUND(AVG(a.annual_precip_mm), 1) AS avg_precip_mm,
    ROUND(AVG(a.fertilizer_kg_ha), 1) AS avg_fertilizer_kg_ha,
    ROUND(AVG(a.yield_t_ha), 2) AS avg_yield_t_ha
FROM agri_indicators a
JOIN countries c ON a.country_code = c.country_code
GROUP BY c.country_name, c.sub_region, c.income_group
HAVING COUNT(a.record_id) >= 20
   AND AVG(a.yield_t_ha) < 1.20
ORDER BY avg_yield_t_ha ASC;


-- Query 3 (CTE + Window Function RANK() OVER PARTITION BY): Top 3 Highest-Yielding Countries per Sub-Region
-- Answers: Which countries lead cereal productivity within each Sub-Saharan African sub-region?
WITH country_means AS (
    SELECT
        c.sub_region,
        c.country_name,
        ROUND(AVG(a.yield_t_ha), 2) AS avg_yield_t_ha,
        ROUND(AVG(a.fertilizer_kg_ha), 1) AS avg_fertilizer_kg_ha,
        ROUND(SUM(a.cereal_prod_tonnes), 0) AS cumulative_tonnes
    FROM agri_indicators a
    JOIN countries c ON a.country_code = c.country_code
    GROUP BY c.sub_region, c.country_name
),
ranked_countries AS (
    SELECT
        sub_region,
        country_name,
        avg_yield_t_ha,
        avg_fertilizer_kg_ha,
        cumulative_tonnes,
        RANK() OVER (PARTITION BY sub_region ORDER BY avg_yield_t_ha DESC) AS sub_region_rank
    FROM country_means
)
SELECT
    sub_region,
    sub_region_rank,
    country_name,
    avg_yield_t_ha,
    avg_fertilizer_kg_ha,
    cumulative_tonnes
FROM ranked_countries
WHERE sub_region_rank <= 3
ORDER BY sub_region, sub_region_rank;


-- Query 4 (CTE + Window Function LAG()): Year-over-Year Kenya Cereal Yield & Production Trajectory (1990-2023)
-- Answers: How has Kenya's cereal yield changed year-over-year relative to regional benchmarks?
WITH kenya_annual AS (
    SELECT
        a.year,
        ROUND(a.annual_precip_mm, 1) AS precip_mm,
        ROUND(a.fertilizer_kg_ha, 1) AS fertilizer_kg_ha,
        ROUND(a.yield_t_ha, 2) AS kenya_yield_t_ha,
        ROUND(a.cereal_prod_tonnes, 0) AS kenya_prod_tonnes
    FROM agri_indicators a
    WHERE a.country_code = 'KEN'
)
SELECT
    year,
    precip_mm,
    fertilizer_kg_ha,
    kenya_yield_t_ha,
    LAG(kenya_yield_t_ha) OVER (ORDER BY year) AS prev_year_yield,
    ROUND(
        (kenya_yield_t_ha - LAG(kenya_yield_t_ha) OVER (ORDER BY year))
        / LAG(kenya_yield_t_ha) OVER (ORDER BY year) * 100,
        1
    ) AS yoy_yield_change_pct,
    kenya_prod_tonnes
FROM kenya_annual
WHERE year >= 2010
ORDER BY year;


-- Query 5 (CASE WHEN Rainfall Regime Segmentation): Cereal Yield Across Annual Precipitation Regimes
-- Answers: How do cereal yields respond across arid (< 600 mm), moderate (600-1,100 mm), and high (> 1,100 mm) rainfall regimes?
SELECT
    CASE
        WHEN annual_precip_mm < 600 THEN '1. Arid / Semi-Arid (< 600 mm/yr)'
        WHEN annual_precip_mm BETWEEN 600 AND 1100 THEN '2. Moderate Rainfall (600-1,100 mm/yr)'
        ELSE '3. High Rainfall (> 1,100 mm/yr)'
    END AS rainfall_regime,
    COUNT(*) AS country_years,
    ROUND(AVG(annual_precip_mm), 1) AS mean_precip_mm,
    ROUND(AVG(fertilizer_kg_ha), 1) AS mean_fertilizer_kg_ha,
    ROUND(AVG(yield_t_ha), 2) AS mean_yield_t_ha
FROM agri_indicators
GROUP BY 1
ORDER BY 1;


-- Query 6 (Fertilizer Intensity Tier Comparison): Yield Response to Fertilizer Application Tiers
-- Answers: How strongly does fertilizer adoption (kg/ha) separate low-yield vs high-yield countries?
SELECT
    CASE
        WHEN fertilizer_kg_ha < 10 THEN '1. Low Input (< 10 kg/ha)'
        WHEN fertilizer_kg_ha BETWEEN 10 AND 30 THEN '2. Moderate Input (10-30 kg/ha)'
        ELSE '3. Intensive Input (> 30 kg/ha)'
    END AS input_tier,
    COUNT(*) AS country_years,
    ROUND(AVG(fertilizer_kg_ha), 1) AS avg_fertilizer_kg_ha,
    ROUND(AVG(yield_t_ha), 2) AS avg_yield_t_ha,
    ROUND(AVG(cereal_prod_tonnes), 0) AS avg_annual_tonnes
FROM agri_indicators
GROUP BY 1
ORDER BY 1;
