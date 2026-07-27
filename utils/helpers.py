import re
from typing import Optional


def parse_price(price_str: Optional[str]) -> Optional[float]:
    """Parse a localized price string (e.g. '$19.99', '19,99 €', '1.299,50 zł',
    '1,299.50 USD') into a float. Returns None if no numeric value found."""
    if price_str is None:
        return None

    s = str(price_str).strip()
    if not s or s.lower() in {"free", "free to play", "n/a", "-"}:
        return 0.0 if "free" in s.lower() else None

    # Keep digits, separators, and minus sign
    cleaned = re.sub(r"[^\d,.\-]", "", s)
    if not cleaned:
        return None

    has_comma = "," in cleaned
    has_dot = "." in cleaned

    if has_comma and has_dot:
        # Whichever appears LAST is the decimal separator
        if cleaned.rfind(",") > cleaned.rfind("."):
            cleaned = cleaned.replace(".", "").replace(",", ".")
        else:
            cleaned = cleaned.replace(",", "")
    elif has_comma:
        # Comma is decimal only if it has 1-2 trailing digits and appears once
        parts = cleaned.split(",")
        if len(parts) == 2 and 1 <= len(parts[1]) <= 2:
            cleaned = cleaned.replace(",", ".")
        else:
            cleaned = cleaned.replace(",", "")
    # else: only dot — leave as-is

    try:
        return float(cleaned)
    except ValueError:
        return None
