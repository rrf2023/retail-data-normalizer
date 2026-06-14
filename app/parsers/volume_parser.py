import re


def extract_volume_weight(text):
    """
    Extract volume/weight and return (value, unit).
    Convert liters -> ml, kg -> g.
    """
    text = text.replace(",", ".").lower()

    patterns = [
        (r"(\d+(?:\.\d+)?)\s*л", 1000, "ml"),
        (r"(\d+(?:\.\d+)?)\s*l", 1000, "ml"),
        (r"(\d+(?:\.\d+)?)\s*ml", 1, "ml"),
        (r"(\d+(?:\.\d+)?)\s*мл", 1, "ml"),
        (r"(\d+(?:\.\d+)?)\s*кг", 1000, "g"),
        (r"(\d+(?:\.\d+)?)\s*kg", 1000, "g"),
        (r"(\d+(?:\.\d+)?)\s*г", 1, "g"),
        (r"(\d+(?:\.\d+)?)\s*g", 1, "g"),
    ]

    for pattern, factor, unit in patterns:
        match = re.search(pattern, text)

        if match:
            value = float(match.group(1)) * factor
            return int(value), unit

    return None, None
