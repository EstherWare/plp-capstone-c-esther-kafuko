from pathlib import Path
import sqlite3
import textwrap

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.backends.backend_pdf import PdfPages
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo
from scipy.stats import ttest_ind


ROOT = Path(__file__).resolve().parents[1]
REPORTS = Path(__file__).resolve().parent
DATABASE = ROOT / "database" / "healthcare.db"
NAVY = "#15324b"
BLUE = "#2878a5"
TEAL = "#4a9d91"


def load_data() -> pd.DataFrame:
    with sqlite3.connect(DATABASE) as connection:
        return pd.read_sql(
            "SELECT * FROM patients",
            connection,
            parse_dates=["admission_date", "discharge_date"],
        )


def add_text_page(
    pdf: PdfPages, title: str, sections: list[tuple[str, str]]
) -> None:
    fig = plt.figure(figsize=(8.27, 11.69), facecolor="white")
    fig.text(0.09, 0.94, title, fontsize=22, weight="bold", color=NAVY)
    y = 0.87
    for heading, body in sections:
        fig.text(0.09, y, heading, fontsize=13, weight="bold", color=BLUE)
        y -= 0.035
        wrapped = textwrap.fill(body, width=92)
        fig.text(
            0.09, y, wrapped, fontsize=10.5, color="#263746", linespacing=1.5
        )
        y -= 0.035 * (wrapped.count("\n") + 2)
    fig.text(
        0.09,
        0.035,
        "PLP Data Analytics Capstone | Simulated Kaggle data | December 2026",
        fontsize=8,
        color="#647887",
    )
    pdf.savefig(fig, bbox_inches="tight")
    plt.close(fig)


def build_executive_summary(df: pd.DataFrame) -> None:
    total_visits = len(df)
    valid_stays = df["length_of_stay"].dropna()
    total_billing = df["bill_amount"].sum()
    average_bill = df["bill_amount"].mean()
    department_visits = df.groupby("department").size()
    leader = department_visits.idxmax()
    diagnosis_means = df.groupby("diagnosis")["bill_amount"].mean()
    top_diagnosis = diagnosis_means.idxmax()
    with PdfPages(REPORTS / "executive_summary.pdf") as pdf:
        add_text_page(
            pdf,
            "Executive Summary",
            [
                (
                    "Big Idea",
                    "Demonstrate a reproducible analytics workflow for a Hospital "
                    "Operations Manager to examine visit volumes and bill amounts. "
                    "The Kaggle publisher describes this dataset as simulated; these "
                    "results do not describe an actual hospital. Source: Kaggle "
                    "Healthcare Patient Analytics Dataset, CC BY-SA 4.0.",
                ),
                (
                    "Key Findings",
                    f"The raw and cleaned tables each contain {total_visits:,} visit "
                    f"records. {leader} has the highest volume ({department_visits.max():,} "
                    f"visits); department counts range from {department_visits.min():,} "
                    f"to {department_visits.max():,}. Total billing is "
                    f"{total_billing:,.2f} source units and mean billing is "
                    f"{average_bill:,.2f} source units (currency unspecified). "
                    f"Mean stay is {valid_stays.mean():.1f} days over "
                    f"{valid_stays.count():,} valid date pairs. There are "
                    f"{df['length_of_stay'].isna().sum():,} reversed/unusable date pairs. "
                    f"{top_diagnosis} has the highest diagnosis mean bill "
                    f"({diagnosis_means.max():,.2f} source units).",
                ),
                (
                    "Statistical Test",
                    "A two-sided Welch t-test comparing male and female bills is "
                    "not statistically significant at alpha=0.05 (p="
                    f"{ttest_ind(df.loc[df.gender == 'Male', 'bill_amount'], df.loc[df.gender == 'Female', 'bill_amount'], equal_var=False).pvalue:.4f}). "
                    "Failing to reject the null is not proof of equal means. The "
                    "Other category is not included in this two-group test.",
                ),
            ],
        )
        add_text_page(
            pdf,
            "Recommendations, Impact & Limitations",
            [
                (
                    "Recommendations",
                    "1. Keep conclusions limited to simulated records; do not make "
                    "real staffing or clinical decisions from them. 2. Investigate "
                    "the 4,382 reversed admission/discharge pairs before interpreting "
                    "length of stay; keep the valid denominator visible. 3. Confirm "
                    "billing units/currency with the source before describing costs. "
                    "4. Validate any candidate patterns using approved real data.",
                ),
                (
                    "Business Impact",
                    "The deliverable demonstrates how to audit, clean, query, and "
                    "communicate healthcare-style data. No real-world financial or "
                    "patient outcome impact can be inferred from this simulated dataset.",
                ),
                (
                    "Limitations",
                    "The source identifies itself as simulated and does not specify "
                    "currency or a detailed generation method. The chronology issue "
                    "affects 4,382 records; valid length-of-stay analysis uses 13,116. "
                    "The two-group t-test is descriptive, not causal.",
                ),
            ],
        )


def build_dashboard_preview(df: pd.DataFrame) -> None:
    department = df.groupby("department").size().sort_values()
    diagnosis = df.groupby("diagnosis")["bill_amount"].mean().sort_values()
    monthly = (
        df.assign(
            admission_month=df["admission_date"].dt.to_period("M").astype(str)
        )
        .groupby("admission_month")
        .size()
    )
    valid_stays = df["length_of_stay"].dropna()
    fig = plt.figure(figsize=(14, 8), facecolor="#f5f7fa")
    fig.suptitle(
        "Healthcare Patient Analytics | Simulated Data Preview",
        x=0.06,
        y=0.97,
        ha="left",
        fontsize=18,
        weight="bold",
        color=NAVY,
    )
    fig.text(
        0.07, 0.735,
        "PREVIEW FILTERS (not interactive)     Department: All     Admission dates: All",
        fontsize=9, color="#526777",
        bbox={"boxstyle": "round,pad=0.5", "facecolor": "white", "edgecolor": "#c7d3dc"},
    )
    metrics = [
        ("VISIT RECORDS", f"{len(df):,}"),
        ("TOTAL BILLING", f"{df['bill_amount'].sum()/1e9:.2f}B units"),
        ("MEAN BILL", f"{df['bill_amount'].mean():,.0f} units"),
        ("MEAN VALID STAY", f"{valid_stays.mean():.1f} days"),
    ]
    for i, (label, value) in enumerate(metrics):
        ax = fig.add_axes([0.06 + i * 0.23, 0.78, 0.20, 0.12], facecolor="white")
        ax.axis("off")
        ax.text(0.08, 0.72, label, fontsize=9, weight="bold", color="#647887")
        ax.text(0.08, 0.22, value, fontsize=15, weight="bold", color=NAVY)
    ax1 = fig.add_axes([0.07, 0.43, 0.40, 0.27], facecolor="white")
    department.plot(kind="barh", ax=ax1, color=BLUE)
    ax1.set_title("Visits by department", loc="left", color=NAVY)
    ax1.set_xlabel("Simulated visits")
    ax2 = fig.add_axes([0.54, 0.43, 0.39, 0.27], facecolor="white")
    diagnosis.plot(kind="barh", ax=ax2, color=TEAL)
    ax2.set_title("Mean bill by diagnosis", loc="left", color=NAVY)
    ax2.set_xlabel("Unspecified source units")
    ax3 = fig.add_axes([0.07, 0.10, 0.86, 0.24], facecolor="white")
    monthly.plot(ax=ax3, color=BLUE, linewidth=1.8)
    ax3.set_title(
        "Visits by admission month (simulated; not a demand forecast)",
        loc="left",
        color=NAVY,
    )
    ax3.set_ylabel("Visits")
    ax3.set_xlabel("")
    fig.savefig(REPORTS / "dashboard.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def build_stakeholder_workbook(df: pd.DataFrame) -> None:
    summary = (
        df.groupby("department")
        .agg(
            visits=("age", "size"),
            total_billing=("bill_amount", "sum"),
            mean_bill=("bill_amount", "mean"),
            mean_valid_stay=("length_of_stay", "mean"),
            valid_stay_records=("length_of_stay", "count"),
        )
        .reset_index()
        .sort_values("visits", ascending=False)
    )
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Department Summary"
    headers = [
        "Department",
        "Visits",
        "Total Billing (Source Units)",
        "Mean Bill (Source Units)",
        "Mean Valid Stay (Days)",
        "Valid Stay Records",
    ]
    sheet.append(headers)
    for row in summary.itertuples(index=False, name=None):
        sheet.append(list(row))
    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")
    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions
    for column in sheet.columns:
        width = max(len(str(cell.value or "")) for cell in column) + 2
        sheet.column_dimensions[column[0].column_letter].width = min(width, 32)
    table = Table(displayName="DepartmentSummary", ref=sheet.dimensions)
    table.tableStyleInfo = TableStyleInfo(
        name="TableStyleMedium2",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False,
    )
    sheet.add_table(table)
    workbook.save(REPORTS / "stakeholder_summary.xlsx")


def build_slides(df: pd.DataFrame) -> None:
    visits_by_department = df.groupby("department").size().sort_values()
    total_billing = df["bill_amount"].sum()
    average_bill = df["bill_amount"].mean()
    valid_stays = df["length_of_stay"].dropna()
    male = df.loc[df.gender == "Male", "bill_amount"]
    female = df.loc[df.gender == "Female", "bill_amount"]
    p_value = ttest_ind(male, female, equal_var=False).pvalue
    diagnosis_means = df.groupby("diagnosis")["bill_amount"].mean()
    top_diagnosis = diagnosis_means.idxmax()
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
        [
            "Healthcare Patient Analytics",
            "PLP Capstone | Track C",
            "Esther Kafuko",
            "A reproducible analysis of a simulated Kaggle dataset",
        ],
        [
            "Stakeholder: Hospital Operations Manager",
            "Decision context: how could department workload and bill patterns be reviewed?",
            "Questions: which departments have most visits; how do bills vary; what data-quality issues matter?",
            "The simulated data demonstrate the method, not real operational evidence.",
        ],
        [
            "17,498 simulated visit records from Kaggle.",
            "Fields include age, gender, department, diagnosis, treatment, dates, status, and bill amount.",
            "CC BY-SA 4.0; source and field notes in data/README.md.",
            "Billing unit/currency is not specified by the source.",
        ],
        [
            "No missing values, exact duplicate rows, or duplicate IDs found.",
            "4,382 visits have discharge before admission.",
            "Retain these rows for non-stay analyses; set derived stay missing.",
            "Remove patient ID, names, phone, and email before analysis and publication.",
        ],
        [
            f"{visits_by_department.idxmax()}: {visits_by_department.max():,} visits",
            "Department visits (ranked)",
            "Volumes range from 2,453 to 2,581 records.",
        ],
        [
            "SQL includes visit counts, diagnosis aggregation, HAVING, a department JOIN, and a billing rank window.",
            "JOIN uses a project-created analytic department grouping, not a source clinical classification.",
            "Monthly counts are descriptive only; no demand forecast is claimed.",
        ],
        [
            f"Total bill amount: {total_billing:,.2f} unspecified source units",
            f"Mean bill: {average_bill:,.2f} source units",
            f"{top_diagnosis} records have the highest diagnosis mean bill ({diagnosis_means.max():,.2f} source units).",
            f"Mean stay: {valid_stays.mean():.1f} days over {valid_stays.count():,} valid date pairs",
            f"Welch male/female bill test: p={p_value:.4f}; fail to reject equal means at alpha 0.05.",
        ],
        [
            "Static dashboard preview shows department volumes, diagnosis bills, monthly admissions, and KPIs.",
            "A live Looker Studio link is listed in the README; verify reviewer access.",
            "All trends are from simulated records, not an actual hospital.",
        ],
        [
            "Do not use simulated patterns for staffing or clinical decisions.",
            "Investigate the 4,382 reversed date pairs and report valid stay denominator.",
            "Confirm billing units and validate any hypotheses with governed real data.",
            "Limitations: simulated data, unspecified currency, and chronology issues.",
        ],
        [
            "3-minute code walk-through",
            "0:00–0:45 | src/cleaning.py: identifier removal and chronology treatment.",
            "0:45–1:30 | notebooks/01_cleaning.ipynb: six-dimension audit and SQLite load.",
            "1:30–2:15 | notebooks/03_analysis.ipynb: SQL through pd.read_sql and KPI definitions.",
            "2:15–3:00 | Welch test, interpretation, and simulated-data limitation.",
            "After minute 10: five minutes for panel questions.",
        ],
    ]
    with PdfPages(REPORTS / "slides.pdf") as pdf:
        for index, (title, duration) in enumerate(schedule, start=1):
            fig = plt.figure(figsize=(13.33, 7.5), facecolor="white")
            fig.text(0.06, 0.91, title, fontsize=24, weight="bold", color=NAVY)
            fig.text(0.94, 0.92, duration, fontsize=11, ha="right", color=BLUE)
            body = slide_text[index - 1]
            if index == 5:
                ax = fig.add_axes([0.08, 0.20, 0.58, 0.60])
                visits_by_department.plot(kind="barh", ax=ax, color=BLUE)
                ax.set_xlabel("Simulated visit count")
                ax.set_title("Visits by department")
                items = body
                y = 0.76
                for item in items:
                    fig.text(
                        0.70, y, textwrap.fill(item, 34), fontsize=12,
                        color="#263746", va="top"
                    )
                    y -= 0.15
            elif index == 8:
                ax = fig.add_axes([0.06, 0.20, 0.62, 0.61])
                ax.imshow(plt.imread(REPORTS / "dashboard.png"))
                ax.axis("off")
                y = 0.76
                for item in body:
                    fig.text(
                        0.70, y, textwrap.fill(item, 32), fontsize=11,
                        color="#263746", va="top"
                    )
                    y -= 0.16
            else:
                y = 0.76
                for item in body:
                    fig.text(
                        0.09, y, "• " + textwrap.fill(item, 110),
                        fontsize=15, color="#263746", va="top", linespacing=1.4
                    )
                    y -= 0.14 if len(item) < 100 else 0.19
            fig.text(
                0.06, 0.06, f"PLP Data Analytics Capstone | {index:02}/10",
                fontsize=9, color="#647887"
            )
            pdf.savefig(fig, bbox_inches="tight")
            plt.close(fig)


def main() -> None:
    data = load_data()
    build_executive_summary(data)
    build_dashboard_preview(data)
    build_stakeholder_workbook(data)
    build_slides(data)


if __name__ == "__main__":
    main()
