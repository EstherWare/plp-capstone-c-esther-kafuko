"""
Official Public Data Fetcher for Track C Capstone:
Pulls real agricultural & climate indicators across 48 Sub-Saharan African countries (1990-2023)
directly from the World Bank Open Data v2 API (CC BY 4.0).
"""
import requests
import pandas as pd


SSA_COUNTRIES = {
    # East Africa
    "KEN": ("Kenya", "East Africa"), "TZA": ("Tanzania", "East Africa"),
    "UGA": ("Uganda", "East Africa"), "RWA": ("Rwanda", "East Africa"),
    "BDI": ("Burundi", "East Africa"), "ETH": ("Ethiopia", "East Africa"),
    "SOM": ("Somalia", "East Africa"), "SSD": ("South Sudan", "East Africa"),
    "ERI": ("Eritrea", "East Africa"), "DJI": ("Djibouti", "East Africa"),
    "SDN": ("Sudan", "East Africa"), "MDG": ("Madagascar", "East Africa"),
    "MWI": ("Malawi", "East Africa"), "MOZ": ("Mozambique", "East Africa"),
    "ZMB": ("Zambia", "East Africa"), "ZWE": ("Zimbabwe", "East Africa"),
    "MUS": ("Mauritius", "East Africa"), "SYC": ("Seychelles", "East Africa"),
    "COM": ("Comoros", "East Africa"),
    # West Africa
    "NGA": ("Nigeria", "West Africa"), "GHA": ("Ghana", "West Africa"),
    "CIV": ("Cote d'Ivoire", "West Africa"), "SEN": ("Senegal", "West Africa"),
    "MLI": ("Mali", "West Africa"), "BFA": ("Burkina Faso", "West Africa"),
    "NER": ("Niger", "West Africa"), "GIN": ("Guinea", "West Africa"),
    "BEN": ("Benin", "West Africa"), "TGO": ("Togo", "West Africa"),
    "SLE": ("Sierra Leone", "West Africa"), "LBR": ("Liberia", "West Africa"),
    "MRT": ("Mauritania", "West Africa"), "GMB": ("Gambia, The", "West Africa"),
    "GNB": ("Guinea-Bissau", "West Africa"), "CPV": ("Cabo Verde", "West Africa"),
    # Central Africa
    "CMR": ("Cameroon", "Central Africa"), "COD": ("Congo, Dem. Rep.", "Central Africa"),
    "COG": ("Congo, Rep.", "Central Africa"), "GAB": ("Gabon", "Central Africa"),
    "TCD": ("Chad", "Central Africa"), "CAF": ("Central African Republic", "Central Africa"),
    "GNQ": ("Equatorial Guinea", "Central Africa"), "STP": ("Sao Tome and Principe", "Central Africa"),
    # Southern Africa
    "ZAF": ("South Africa", "Southern Africa"), "BWA": ("Botswana", "Southern Africa"),
    "NAM": ("Namibia", "Southern Africa"), "LSO": ("Lesotho", "Southern Africa"),
    "SWZ": ("Eswatini", "Southern Africa"), "AGO": ("Angola", "Southern Africa"),
}

INDICATORS = {
    "AG.YLD.CREL.KG": "cereal_yield_kg_ha",
    "AG.PRD.CREL.MT": "cereal_prod_tonnes",
    "AG.LND.ARBL.ZS": "arable_land_pct",
    "AG.LND.PRCP.MM": "annual_precip_mm",
    "AG.CON.FERT.ZS": "fertilizer_kg_ha",
}


def fetch_world_bank_agri_data(start_year: int = 1990, end_year: int = 2023):
    """
    Fetches real World Bank Open Data indicators for Sub-Saharan Africa.
    Returns (countries_df, raw_long_df).
    """
    # 1. Fetch official country metadata from World Bank API
    meta_url = "https://api.worldbank.org/v2/country?region=SSF&format=json&per_page=100"
    meta_resp = requests.get(meta_url, timeout=30).json()
    meta_rows = []
    for item in meta_resp[1]:
        iso3 = item["id"]
        if iso3 in SSA_COUNTRIES:
            meta_rows.append({
                "country_code": iso3,
                "country_name": SSA_COUNTRIES[iso3][0],
                "sub_region": SSA_COUNTRIES[iso3][1],
                "income_group": item["incomeLevel"]["value"],
            })
    countries_df = pd.DataFrame(meta_rows).sort_values("country_code").reset_index(drop=True)

    # 2. Fetch all 5 indicators across 1990-2023 (> 8,000 real indicator observations)
    long_records = []
    for ind_code, ind_name in INDICATORS.items():
        url = (
            f"https://api.worldbank.org/v2/country/all/indicator/{ind_code}"
            f"?date={start_year}:{end_year}&format=json&per_page=20000"
        )
        resp = requests.get(url, timeout=60).json()
        for row in resp[1]:
            iso3 = row["countryiso3code"]
            if iso3 in SSA_COUNTRIES:
                long_records.append({
                    "country_code": iso3,
                    "year": int(row["date"]),
                    "indicator_code": ind_code,
                    "indicator_name": ind_name,
                    "value": row["value"],
                })

    raw_long_df = pd.DataFrame(long_records)
    return countries_df, raw_long_df


if __name__ == "__main__":
    c_df, long_df = fetch_world_bank_agri_data()
    c_df.to_csv("data/raw_countries.csv", index=False)
    long_df.to_csv("data/raw_wb_indicators_long.csv", index=False)
    print(f"Fetched {len(c_df)} SSA countries and {len(long_df):,} real World Bank indicator rows.")
