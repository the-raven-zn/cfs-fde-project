"""B2 - Turn your labelling rule into code, and find where two labellers disagree.

The rule (from the labelling guide you write): use GROSS weight; if only a 'Total weight' is shown use that;
convert pounds (lb) to kilograms (1 lb = 0.45359237 kg) and round to the nearest whole kilogram.
Run the tests:  pytest build/b2_labelling -q
"""
import csv
import re

LB_TO_KG = 0.45359237


def load_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def extract_weight_kg(text):
    """Return the weight to record, as an int number of kilograms, following the rule above.
    Examples:
      'Gross weight 1,074 kg / Net weight 1,024 kg'  -> 1074
      'Total weight 5,139 lb'                         -> 2331
      'Gross weight 738 kg'                           -> 738
    Hint: commas are thousands separators. Look for the number that follows 'Gross weight' or 'Total weight'.
    Return None if no weight is found."""
    if not text:
        return None
    match = re.search(
        r"(?:Gross|Total)\s+weight\s+([\d,]+(?:\.\d+)?)\s*(kg|lb)",
        text,
        re.IGNORECASE,
    )
    if not match:
        return None
    value = float(match.group(1).replace(",", ""))
    unit = match.group(2).lower()
    if unit == "lb":
        value *= LB_TO_KG
    return int(round(value))


def disagreements(rows):
    """Return the case_ids where labeller_A_weight_kg and labeller_B_weight_kg differ (as numbers), in file order."""
    diffs = []
    for row in rows:
        a = int(row["labeller_A_weight_kg"])
        b = int(row["labeller_B_weight_kg"])
        if a != b:
            diffs.append(row["case_id"])
    return diffs


def matches_rule(rows, labeller_col):
    """Return the case_ids where the labeller's value differs from extract_weight_kg(packing_list_weight_text)."""
    mismatches = []
    for row in rows:
        expected = extract_weight_kg(row["packing_list_weight_text"])
        actual = int(row[labeller_col])
        if actual != expected:
            mismatches.append(row["case_id"])
    return mismatches


if __name__ == "__main__":
    rows = load_rows("data/labelling_two_labellers.csv")
    print("disagree:", disagreements(rows))
    print("A differs from the rule:", matches_rule(rows, "labeller_A_weight_kg"))
    print("B differs from the rule:", matches_rule(rows, "labeller_B_weight_kg"))
