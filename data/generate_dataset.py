import csv
from datetime import datetime, timedelta
from pathlib import Path
import random


OUTPUT = Path(__file__).with_name("healthcare_data.csv")
ROW_COUNT = 17498
SEED = 20261207

DEPARTMENTS = [
    "Cardiology",
    "Dermatology",
    "General Medicine",
    "Neurology",
    "Oncology",
    "Orthopedics",
    "Pediatrics",
]

DIAGNOSES = [
    "Asthma",
    "Cancer",
    "Diabetes",
    "Hypertension",
    "Migraine",
    "Fracture",
    "Influenza",
]

TREATMENTS = [
    "Medication",
    "Physiotherapy",
    "Surgery",
    "Observation",
    "Chemotherapy",
]

STATUS = ["Admitted", "Discharged", "Under Treatment"]
GENDERS = ["Male", "Female", "Non-binary"]


def generate() -> None:
    rng = random.Random(SEED)
    start = datetime(2023, 1, 1)

    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow([
            "patient_id",
            "first_name",
            "last_name",
            "phone",
            "email",
            "age",
            "gender",
            "admission_date",
            "discharge_date",
            "department",
            "diagnosis",
            "treatment",
            "status",
            "bill_amount",
        ])

        for index in range(1, ROW_COUNT + 1):
            age = max(1, min(95, int(rng.gauss(48, 20))))
            admission = start + timedelta(
                days=rng.randrange(365 * 3),
                hours=rng.randrange(24),
            )
            length_of_stay = max(0, int(rng.gauss(182, 55)))
            discharge = admission + timedelta(days=length_of_stay)
            department = rng.choice(DEPARTMENTS)
            diagnosis = rng.choice(DIAGNOSES)
            treatment = rng.choice(TREATMENTS)
            bill = round(
                25000
                + length_of_stay * rng.uniform(350, 650)
                + rng.uniform(-5000, 90000),
                2,
            )

            writer.writerow([
                f"P{index:06d}",
                f"Patient{index}",
                f"Synthetic{index}",
                f"+1555{index:07d}",
                f"patient{index}@example.invalid",
                age,
                rng.choice(GENDERS),
                admission.strftime("%Y-%m-%d"),
                discharge.strftime("%Y-%m-%d"),
                department,
                diagnosis,
                treatment,
                rng.choice(STATUS),
                bill,
            ])


if __name__ == "__main__":
    generate()
