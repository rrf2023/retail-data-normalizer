import os
import pandas as pd
from tqdm import tqdm

from app.config import (
    SHEET_NAME,
    OUTPUT_SUFFIX
)

from app.parsers.volume_parser import (
    extract_volume_weight
)

from app.services.openai_service import (
    get_resume_from_gpt
)


def process_excel(file_path, client):
    """
    Process Excel file:
    - Normalize product descriptions using GPT
    - Extract weight/volume
    - Export enriched Excel file
    """

    # -----------------------------
    # Load Excel
    # -----------------------------
    try:
        df = pd.read_excel(
            file_path,
            sheet_name=SHEET_NAME
        )
    except Exception as e:
        raise Exception(f"Could not open Excel file:\n{e}")

    # -----------------------------
    # Validate required column
    # -----------------------------
    if "Description" not in df.columns:
        raise Exception("Column 'Description' was not found in Excel file.")

    # -----------------------------
    # Output containers
    # -----------------------------
    normalized_descriptions = []
    weight_volume_values = []
    measurement_units = []

    # -----------------------------
    # Processing loop
    # -----------------------------
    for desc in tqdm(
        df["Description"],
        desc="Processing rows",
        unit="row"
    ):
        # Handle empty values
        if pd.isna(desc) or str(desc).strip() == "":
            normalized_descriptions.append("")
            weight_volume_values.append("")
            measurement_units.append("")
            continue

        desc = str(desc)

        # GPT normalization
        normalized = get_resume_from_gpt(client, desc)
        normalized_descriptions.append(normalized)

        # Extract weight/volume
        value, unit = extract_volume_weight(desc)

        weight_volume_values.append(
            value if value is not None else ""
        )

        measurement_units.append(
            unit if unit else ""
        )

    # -----------------------------
    # Assign results to dataframe
    # -----------------------------
    df["Description"] = normalized_descriptions
    df["Weight/Volume"] = weight_volume_values
    df["Measurement Unit"] = measurement_units

    # -----------------------------
    # Save output file
    # -----------------------------
    base, ext = os.path.splitext(file_path)

    output_file = f"{base}{OUTPUT_SUFFIX}.xlsx"

    try:
        df.to_excel(
            output_file,
            sheet_name=SHEET_NAME,
            index=False
        )
    except Exception as e:
        raise Exception(f"Could not save file:\n{e}")

    return output_file
