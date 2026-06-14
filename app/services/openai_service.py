from openai import OpenAI
from app.config import MODEL_NAME, TEMPERATURE


def create_client(api_key):
    """
    Create OpenAI client instance.
    """
    return OpenAI(api_key=api_key)


def get_resume_from_gpt(client, description):
    """
    Normalize raw product description into a clean, structured product label.

    This is a data-cleaning transformation, NOT a creative summarization task.
    """

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            temperature=TEMPERATURE,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a product data normalization engine.\n"
                        "Your task is to convert messy retail product descriptions "
                        "into clean, standardized English product labels.\n\n"

                        "STRICT RULES:\n"
                        "- Output ONLY one line\n"
                        "- No bullet points, no explanations\n"
                        "- No prices or currency values\n"
                        "- No promotional or marketing language\n"
                        "- No repeated product names\n"
                        "- Remove noise such as discounts, article numbers, internal codes\n"
                        "- Keep only: brand, product name, flavor/type, packaging size, key form\n"
                        "- Always standardize units (ml, g, kg)\n"
                        "- Always output in English\n\n"

                        "FORMAT EXAMPLES:\n"
                        "Lay's potato chips, assorted flavors, 240 g\n"
                        "Coca-Cola Zero soft drink, 1 L\n"
                        "Milka milk chocolate bar, 80 g\n"
                        "Mars Max chocolate bar, 81 g"
                    )
                },
                {
                    "role": "user",
                    "content": (
                        "Normalize the following product description into a clean standardized label:\n\n"
                        f"{description}"
                    )
                }
            ]
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"API Error: {e}"
