"""B3 - Read the first test score (standard library only).

Rows of data/first_run_results.csv: case_id, document_type, language, fields_correct_out_of_6, wrong_fields, model_confidence.
wrong_fields lists the wrong field names separated by ';' (empty when all 6 are right).
Run the tests:  pytest build/b3_field_accuracy -q
"""
import csv


def load_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def accuracy(rows):
    """Field accuracy in percent, rounded to 1 decimal: total correct fields / (6 x number of rows) x 100."""
    if not rows:
        return 0.0
    total_correct = sum(int(row["fields_correct_out_of_6"]) for row in rows)
    return round(total_correct / (6 * len(rows)) * 100, 1)


def accuracy_by(rows, column):
    """Return {value: accuracy percent (1 decimal)} for each distinct value of `column` (e.g. 'document_type')."""
    grouped = {}
    for row in rows:
        key = row[column]
        grouped.setdefault(key, []).append(row)
    return {key: accuracy(group) for key, group in grouped.items()}


def wrong_but_confident(rows):
    """Number of rows with fewer than 6 correct fields AND model_confidence == 'High'."""
    return sum(
        1
        for row in rows
        if int(row["fields_correct_out_of_6"]) < 6 and row["model_confidence"] == "High"
    )


def wrong_field_counts(rows):
    """Return {field_name: number of times it was wrong}, most frequent first (a dict in that order)."""
    counts = {}
    for row in rows:
        raw = row.get("wrong_fields", "").strip()
        if not raw:
            continue
        for field in raw.split(";"):
            name = field.strip()
            if name:
                counts[name] = counts.get(name, 0) + 1
    return dict(sorted(counts.items(), key=lambda item: (-item[1], item[0])))


def improvement_log(log_rows):
    """log_rows: rows of data/score_log.csv. Return [(week, points_gained_since_previous_week)] for weeks 2 and later,
    and use the 'field_accuracy_percent' column (convert with int)."""
    gains = []
    for i in range(1, len(log_rows)):
        prev_score = int(log_rows[i - 1]["field_accuracy_percent"])
        curr_score = int(log_rows[i]["field_accuracy_percent"])
        week = int(log_rows[i]["week"])
        gains.append((week, curr_score - prev_score))
    return gains


if __name__ == "__main__":
    rows = load_rows("data/first_run_results.csv")
    print("overall:", accuracy(rows))
    print("by type:", accuracy_by(rows, "document_type"))
    print("by language:", accuracy_by(rows, "language"))
    print("wrong but High confidence:", wrong_but_confident(rows))
    print("wrong fields:", wrong_field_counts(rows))
    print("score log gains:", improvement_log(load_rows("data/score_log.csv")))
