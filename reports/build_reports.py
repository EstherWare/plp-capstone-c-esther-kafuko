from pathlib import Path
import sqlite3
import textwrap

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.backends.backend_pdf import PdfPages


ROOT = Path(__file__).resolve().parents[1]
REPORTS = Path(__file__).resolve().parent
DB_PATH = ROOT / "database" / "healthcare.db"
NAVY = "#15324b"
BLUE = "#2878a5"
TEAL = "#4a9d91"
PALE = "#edf3f7"


def load_data() -> pd.DataFrame:
    with sqlite3.connect(DB_PATH) as connection:
        return pd.read_sql("SELECT * FROM patients", connection)


def add_text_page(pdf: PdfPages, title: str, sections: list[tuple[str, str]]) -> None:
    fig = plt.figure(figsize=(8.27, 11.69), facecolor="white")
    fig.text(0.09, 0.94, title, fontsize=22, weight="bold", color=NAVY)
    y = 0.87
    for heading, body in sections:
        fig.text(0.09, y, heading, fontsize=13, weight="bold", color=BLUE)
        y -= 0.035
        wrapped = textwrap.fill(body, width=92)
        fig.text(0.09, y, wrapped, fontsize=10.5, color="#263746", linespacing=1.5)
        y -= 0.035 * (wrapped.count("\n") + 2)
    fig.text(0.09, 0.035, "PLP Data Analytics Capstone | Synthetic data | December 2026",
             fontsize=8, color="#647887")
    pdf.savefig(fig, bbox_inches="tight")
    plt.close(fig)


def build_executive_summary(df: pd.DataFrame) -> None:
    total = df["bill_amount"].sum()
    average = df["bill_amount"].mean()
    stay = df["length_of_stay"].mean()
    with PdfPages(REPORTS / "executive_summary.pdf") as pdf:
        add_text_page(pdf, "Executive Summary", [
            ("Big Idea",
             "This project analyzes 17,498 synthetic healthcare visits to demonstrate "
             "a reproducible workflow for a Hospital Operations Manager. It illustrates "
             "how to review workload and billing, but does not describe an actual hospital."),
            ("Key Findings",
             f"Dermatology has the most visits (2,583), while counts across seven "
             f"departments are relatively even (2,457–2,583). Total synthetic billing "
             f"is ${total:,.0f}; average billing is ${average:,.0f}. Mean length of stay "
             f"is {stay:.1f} days, an unrealistic generator artifact rather than a "
             "representative hospital benchmark."),
            ("Statistical Test",
             "A two-sided Welch t-test comparing male and female average bills is not "
             "statistically significant (p=0.1924, alpha=0.05). This does not prove the "
             "group means are equivalent and does not establish causation."),
        ])
        add_text_page(pdf, "Recommendations, Impact & Limitations", [
            ("Recommendations",
             "1. Replace the synthetic source with approved, governed hospital data "
             "before making resource-allocation decisions. 2. Validate billing units "
             "and length-of-stay definitions with stakeholders; do not operationalize "
             "the generated 180.8-day average. 3. If confirmed on real data, monitor "
             "monthly department volume, costs, and stay lengths for changes that merit "
             "investigation."),
            ("Business Impact",
             "This workflow demonstrates how aggregated analysis could support capacity "
             "and cost reviews. No real-world financial or patient-outcome impact can be "
             "estimated from synthetic records."),
            ("Limitations",
             "The data are deterministic and synthetic, categories are generated "
             "independently, and patterns do not establish causal relationships or "
             "forecast demand. All measures and recommendations require validation "
             "with appropriately governed real data."),
        ])


def build_dashboard_preview(df: pd.DataFrame) -> None:
    department = df.groupby("department").size().sort_values()
    diagnosis = df.groupby("diagnosis")["bill_amount"].mean().sort_values()
    monthly = (
        df.assign(month=pd.to_datetime(df["admission_date"]).dt.to_period("M").astype(str))
        .groupby("month").size()
    )
    fig = plt.figure(figsize=(14, 8), facecolor="#f5f7fa")
    fig.suptitle("Healthcare Patient Analytics | Static Dashboard Preview",
                 x=0.06, y=0.97, ha="left", fontsize=18, weight="bold", color=NAVY)
    metrics = [
        ("PATIENT VISITS", f"{len(df):,}"),
        ("TOTAL BILLING", f"${df['bill_amount'].sum()/1e9:.2f}B"),
        ("AVERAGE BILL", f"${df['bill_amount'].mean():,.0f}"),
        ("MEAN STAY", f"{df['length_of_stay'].mean():.1f} days"),
    ]
    for i, (label, value) in enumerate(metrics):
        ax = fig.add_axes([0.06 + i * 0.23, 0.78, 0.20, 0.12], facecolor="white")
        ax.axis("off")
        ax.text(0.08, 0.72, label, fontsize=9, weight="bold", color="#647887")
        ax.text(0.08, 0.22, value, fontsize=18, weight="bold", color=NAVY)
    ax1 = fig.add_axes([0.07, 0.43, 0.40, 0.27], facecolor="white")
    department.plot(kind="barh", ax=ax1, color=BLUE)
    ax1.set_title("Visits by department", loc="left", color=NAVY)
    ax1.set_xlabel("Synthetic visit count")
    ax2 = fig.add_axes([0.54, 0.43, 0.39, 0.27], facecolor="white")
    diagnosis.plot(kind="barh", ax=ax2, color=TEAL)
    ax2.set_title("Average bill by diagnosis", loc="left", color=NAVY)
    ax2.set_xlabel("Synthetic billing units")
    ax3 = fig.add_axes([0.07, 0.10, 0.86, 0.24], facecolor="white")
    monthly.plot(ax=ax3, color=BLUE, linewidth=1.8)
    ax3.set_title("Visits by admission month (synthetic; no seasonal inference)",
                  loc="left", color=NAVY)
    ax3.set_ylabel("Visits")
    ax3.set_xlabel("")
    fig.savefig(REPORTS / "dashboard.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def build_slides(df: pd.DataFrame) -> None:
    department = df.groupby("department").size().sort_values(ascending=False)
    diagnosis = df.groupby("diagnosis")["bill_amount"].mean().sort_values(ascending=False)
    monthly = (
        df.assign(month=pd.to_datetime(df["admission_date"]).dt.to_period("M").astype(str))
        .groupby("month").size()
    )
    schedule = [
        ("01 | Opening", "0:30"),
        ("02 | Problem and decision", "0:45"),
        ("03 | Dataset and scope", "0:45"),
        ("04 | Quality and privacy", "0:45"),
        ("05 | EDA findings", "1:00"),
        ("06 | SQL answers", "0:45"),
        ("07 | KPI and statistical test", "1:00"),
        ("08 | Dashboard and story", "0:45"),
        ("09 | Recommendation and limits", "0:45"),
        ("10 | Live code walkthrough", "3:00"),
    ]
    slide_text = [
        ["Healthcare Patient Analytics", "PLP Capstone | Track C",
         "Esther Kafuko", "Decision support demonstration using synthetic data"],
        ["Stakeholder: Hospital Operations Manager",
         "Decision: how to plan department capacity and review billing patterns?",
         "Questions: department workload; diagnosis billing; visit patterns; group differences.",
         "The analysis informs what to investigate—not clinical or staffing decisions directly."],
        ["17,498 generated visit records | 2023–2025 admission dates",
         "Fields: age, gender, department, diagnosis, treatment, dates, status, bill.",
         "Deterministic generator included; no real patient observations.",
         "Generated distributions cannot represent real hospital demand."],
        ["Six audit dimensions: completeness, validity, accuracy, consistency, uniqueness, timeliness.",
         "Reusable `clean_data` removes direct identifiers, parses dates, derives stay length, and logs actions.",
         "Clean table and department lookup are loaded into SQLite.",
         "Synthetic identifiers are removed before analysis."],
        ["Department visits (ranked)"],
        ["SQL results: 17,498 visit rows; all seven departments exceed 2,400 visits.",
         "JOIN links visits to department category.",
         "HAVING filters aggregated department counts.",
         "RANK() window function ranks total billing."],
        ["Total synthetic billing: $2.763B",
         "Average bill: $157,927 | mean stay: 180.8 days",
         "Welch t-test, male vs female billing: p=0.1924; fail to reject equal means at alpha 0.05.",
         "The long stay is a generator artifact; do not treat as a real benchmark."],
        ["Dashboard preview: department volume, average bill by diagnosis, and monthly visits.",
         "Static image export is included in the repository.",
         "Open the Looker Studio link while signed out to verify reviewer access.",
         "The generated monthly pattern is synthetic and is not a forecast."],
        ["Use approved real data to validate volume and billing patterns.",
         "Validate units, dates, and length-of-stay definitions before using KPIs.",
         "This analysis cannot establish causal impact or forecast demand.",
         "Dashboard preview is static; test the Looker Studio link while signed out."],
        ["3-minute code walk-through",
         "0:00–0:45 | `src/cleaning.py`: privacy removals, date validation, cleaning log.",
         "0:45–1:30 | `notebooks/01_cleaning.ipynb`: six-dimension audit and SQLite load.",
         "1:30–2:15 | `notebooks/03_analysis.ipynb`: SQL via `pd.read_sql`, KPI definitions.",
         "2:15–3:00 | Welch test output and interpretation; note synthetic-data limitation.",
         "After minute 10: five minutes for panel questions."],
    ]
    charts = {5: department}
    with PdfPages(REPORTS / "slides.pdf") as pdf:
        for i, (title, duration) in enumerate(schedule, start=1):
            fig = plt.figure(figsize=(13.33, 7.5), facecolor="white")
            fig.text(0.06, 0.91, title, fontsize=24, weight="bold", color=NAVY)
            fig.text(0.94, 0.92, duration, fontsize=11, ha="right", color=BLUE)
            body = slide_text[i - 1]
            if i == 8:
                ax = fig.add_axes([0.06, 0.21, 0.61, 0.60])
                ax.imshow(plt.imread(REPORTS / "dashboard.png"))
                ax.axis("off")
                y = 0.76
                for item in body:
                    fig.text(0.70, y, textwrap.fill(item, 33), fontsize=11,
                             color="#263746", va="top")
                    y -= 0.14
            elif i in charts:
                ax = fig.add_axes([0.08, 0.20, 0.58, 0.60])
                data = charts[i]
                if i == 5:
                    data.sort_values().plot(kind="barh", ax=ax, color=BLUE)
                    ax.set_xlabel("Visit count")
                    ax.set_title("Department visits")
                text_items = body[1:]
                y = 0.76
                for item in text_items:
                    fig.text(0.70, y, textwrap.fill(item, 33), fontsize=11,
                             color="#263746", va="top")
                    y -= 0.13
            else:
                y = 0.76
                for item in body:
                    fig.text(0.09, y, "• " + textwrap.fill(item, 110),
                             fontsize=15, color="#263746", va="top", linespacing=1.4)
                    y -= 0.14 if len(item) < 100 else 0.19
            fig.text(0.06, 0.06, f"PLP Data Analytics Capstone | {i:02}/10",
                     fontsize=9, color="#647887")
            pdf.savefig(fig, bbox_inches="tight")
            plt.close(fig)


def main() -> None:
    df = load_data()
    build_executive_summary(df)
    build_dashboard_preview(df)
    build_slides(df)


if __name__ == "__main__":
    main()
