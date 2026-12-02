-- ============================================================================
-- Track C Capstone: Kenya County Crop Yield & Climate Analysis (2018-2025)
-- File: sql/queries.sql
-- Author: Esther Kafuko (PLP Data Analytics Cohort 7)
-- Database: SQLite (data/kenya_agri.db)
-- ============================================================================

-- Query 1 (JOIN + Aggregation): Total Production, Area, and Mean Yield by Agro-Ecological Zone
-- Answers: Which agro-ecological zones generate the highest staple output and average yields?
SELECT
    c.agro_zone,
    COUNT(DISTINCT c.county_id) AS county_count,
    ROUND(SUM(p.area_planted_ha), 0) AS total_area_ha,
    ROUND(SUM(p.production_tonnes), 0) AS total_production_tonnes,
    ROUND(AVG(p.yield_t_ha), 2) AS avg_yield_t_ha,
    ROUND(AVG(p.rainfall_mm), 1) AS avg_seasonal_rainfall_mm
FROM crop_production p
JOIN counties c ON p.county_id = c.county_id
GROUP BY c.agro_zone
ORDER BY avg_yield_t_ha DESC;


-- Query 2 (JOIN + GROUP BY + HAVING): Priority Vulnerable Counties with Chronically Low Maize Yields
-- Answers: Which counties have an average Maize yield strictly below 1.20 t/ha despite >= 15 reporting blocks?
SELECT
    c.county_name,
    c.region,
    c.agro_zone,
    COUNT(p.record_id) AS reporting_blocks,
    ROUND(AVG(p.rainfall_mm), 1) AS avg_rainfall_mm,
    ROUND(AVG(p.fertilizer_subsidy_pct), 1) AS avg_subsidy_pct,
    ROUND(AVG(p.yield_t_ha), 2) AS avg_maize_yield_t_ha
FROM crop_production p
JOIN counties c ON p.county_id = c.county_id
WHERE p.crop = 'Maize'
GROUP BY c.county_name, c.region, c.agro_zone
HAVING COUNT(p.record_id) >= 15
   AND AVG(p.yield_t_ha) < 1.20
ORDER BY avg_maize_yield_t_ha ASC;


-- Query 3 (Window Function - RANK() OVER PARTITION BY): Top 3 Highest-Yielding Counties per Crop
-- Answers: Which counties lead productivity within each individual staple crop category?
WITH crop_county_summary AS (
    SELECT
        p.crop,
        c.county_name,
        c.agro_zone,
        ROUND(AVG(p.yield_t_ha), 2) AS avg_yield_t_ha,
        ROUND(SUM(p.production_tonnes), 0) AS total_tonnes
    FROM crop_production p
    JOIN counties c ON p.county_id = c.county_id
    GROUP BY p.crop, c.county_name, c.agro_zone
),
ranked_counties AS (
    SELECT
        crop,
        county_name,
        agro_zone,
        avg_yield_t_ha,
        total_tonnes,
        RANK() OVER (PARTITION BY crop ORDER BY avg_yield_t_ha DESC) AS yield_rank
    FROM crop_county_summary
)
SELECT
    crop,
    yield_rank,
    county_name,
    agro_zone,
    avg_yield_t_ha,
    total_tonnes
FROM ranked_counties
WHERE yield_rank <= 3
ORDER BY crop, yield_rank;


-- Query 4 (CTE + Window Function LAG()): Year-over-Year National Maize Production & Yield Trend (2018-2025)
-- Answers: How have national Maize yields and output shifted year-over-year, especially during drought years?
WITH annual_maize AS (
    SELECT
        year,
        ROUND(AVG(rainfall_mm), 1) AS avg_rainfall_mm,
        ROUND(AVG(yield_t_ha), 2) AS avg_yield_t_ha,
        ROUND(SUM(production_tonnes), 0) AS total_production_tonnes
    FROM crop_production
    WHERE crop = 'Maize'
    GROUP BY year
)
SELECT
    year,
    avg_rainfall_mm,
    avg_yield_t_ha,
    total_production_tonnes,
    LAG(avg_yield_t_ha) OVER (ORDER BY year) AS prev_year_yield,
    ROUND(
        (avg_yield_t_ha - LAG(avg_yield_t_ha) OVER (ORDER BY year))
        / LAG(avg_yield_t_ha) OVER (ORDER BY year) * 100,
        1
    ) AS yoy_yield_change_pct
FROM annual_maize
ORDER BY year;


-- Query 5 (CASE WHEN Rainfall Regime Segmentation): Crop Yield Response Across Rainfall Thresholds
-- Answers: How sharply do Maize yields collapse when seasonal rainfall drops below 300 mm?
SELECT
    CASE
        WHEN rainfall_mm < 300 THEN '1. Severe Deficit (< 300 mm)'
        WHEN rainfall_mm BETWEEN 300 AND 500 THEN '2. Moderate Rainfall (300-500 mm)'
        ELSE '3. Adequate Rainfall (> 500 mm)'
    END AS rainfall_regime,
    COUNT(*) AS observations,
    ROUND(AVG(rainfall_mm), 1) AS mean_rainfall_mm,
    ROUND(AVG(yield_t_ha), 2) AS mean_maize_yield_t_ha,
    ROUND(MIN(yield_t_ha), 2) AS min_yield_t_ha,
    ROUND(MAX(yield_t_ha), 2) AS max_yield_t_ha
FROM crop_production
WHERE crop = 'Maize'
GROUP BY 1
ORDER BY 1;


-- Query 6 (Seasonality Comparison): Long Rains vs Short Rains Output Share by Crop
-- Answers: What share of national production comes from Long Rains vs Short Rains for each crop?
SELECT
    crop,
    season,
    COUNT(*) AS reporting_blocks,
    ROUND(AVG(rainfall_mm), 1) AS avg_rain_mm,
    ROUND(AVG(yield_t_ha), 2) AS avg_yield_t_ha,
    ROUND(SUM(production_tonnes), 0) AS total_tonnes
FROM crop_production
GROUP BY crop, season
ORDER BY crop, season;
