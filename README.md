# AI Product Description Normalizer

An AI-powered data processing tool that standardizes messy retail product descriptions into clean, structured, and analytics-ready formats using OpenAI models and automated metadata extraction.

This project simulates a real-world **retail data engineering pipeline**, where inconsistent product catalog data is transformed into a structured dataset suitable for search, analytics, and e-commerce systems.

---

## Problem

Retail product data is often inconsistent:

- Multiple languages
- Duplicate or noisy descriptions
- Embedded pricing and promotional text
- Inconsistent weight/volume formats

This makes it difficult to:
- analyze product catalogs
- build search systems
- maintain clean inventories

---

## Solution

This tool automates the normalization process:

- Uses GPT to standardize product descriptions
- Removes noise (prices, marketing text, duplicates)
- Extracts structured attributes (weight/volume)
- Converts units into consistent format (ml, g)
- Outputs clean Excel datasets ready for downstream use

---

## Features

- GPT-powered product normalization
- One-line standardized product labels
- Automatic weight/volume extraction
- Unit normalization:
  - liters → ml
  - kg → g
- Excel input/output pipeline
- Progress tracking via tqdm
- Simple GUI-based workflow (Tkinter)
- Secure API key input (no hardcoded secrets)

---

## Workflow

```text
Launch Application
    ↓
Enter OpenAI API Key
    ↓
Select Excel File
    ↓
AI Product Normalization
    ↓
Metadata Extraction (Weight / Volume)
    ↓
Export Clean Excel Dataset

Example Transformation

Input (raw retail data)

Description

TULLAMORE 0,5л 40%
Dove shampoo 400мл
Coca Cola Zero 1L
Output (clean structured dataset)
Description	Weight/Volume	Measurement Unit
Irish blended whiskey Tullamore Dew, alc. 40%, 500 ml	500	ml
Dove shampoo, 400 ml	400	ml
Coca-Cola Zero, 1000 ml	1000	ml

Installation

Clone the repository:

git clone https://github.com/rrf2023/product-description-normalizer.git
cd product-description-normalizer

Install dependencies:

pip install -r requirements.txt

Run the application:

python -m app.main

Input Requirements

Excel format: .xlsx or .xls
Sheet name: Sheet1
Required column:
Description

Output

The processed file is saved as:

original_filename_with_resume.xlsx

Output columns:

Description (normalized)
Weight/Volume
Measurement Unit

Tech Stack
Python
Pandas
OpenAI API
Tkinter (GUI)
TQDM (progress tracking)


Use cases

Retail catalog cleaning
E-commerce product normalization
Analytics dataset preparation
Search indexing pipelines
