import os
import sys

# --------------------------------------------------
# FIX: ensure project root is on sys.path
# This allows: python app/main.py AND python -m app.main
# --------------------------------------------------

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, ".."))

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


# Now safe to import app modules
from app.services.openai_service import create_client
from app.ui.dialogs import (
    get_api_key,
    select_excel_file,
    show_error,
    show_success,
    show_warning
)
from app.processors.excel_processor import process_excel


def main():
    # Step 1: API key
    api_key = get_api_key()

    if not api_key:
        return

    client = create_client(api_key)

    # Step 2: Select file
    file_path = select_excel_file()

    if not file_path:
        show_warning(
            "No File Selected",
            "No Excel file was selected."
        )
        return

    # Step 3: Process file
    try:
        output_file = process_excel(file_path, client)

        show_success(
            f"File saved successfully:\n\n{output_file}"
        )

    except Exception as e:
        show_error(
            "Processing Error",
            str(e)
        )


if __name__ == "__main__":
    main()