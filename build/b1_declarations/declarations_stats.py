"""B1 - Size the problem from the 120-shipment sample (standard library only).

Each row of data/declarations_sample.csv is a dict of text values. Numbers are stored as text,
so convert them with int(...). Run the tests:  pytest build/b1_declarations -q
"""
import csv
from statistics import median

STAGES = [
    "days_waiting_for_client_documents",
    "days_in_clerk_queue",
    "days_customs_review",
    "days_rework_after_rejection",
]


def load_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def stage_averages(rows):
    """Return {stage_column: average days, rounded to 1 decimal} for each column in STAGES."""
    if not rows:
        return {stage: 0.0 for stage in STAGES}
    return {
        stage: round(sum(int(row[stage]) for row in rows) / len(rows), 1)
        for stage in STAGES
    }


def median_total_days(rows):
    """Median of total_days_to_clearance."""
    return float(median(int(row["total_days_to_clearance"]) for row in rows))


def share_incomplete(rows):
    """Share (0 to 1) of rows where documents_complete_at_receipt == 'N'."""
    if not rows:
        return 0.0
    return sum(1 for row in rows if row["documents_complete_at_receipt"] == "N") / len(rows)


def share_rejected(rows):
    """Share (0 to 1) of rows where rejected_first_time == 'Y'."""
    if not rows:
        return 0.0
    return sum(1 for row in rows if row["rejected_first_time"] == "Y") / len(rows)


def cfs_demurrage_sample(rows):
    """Total demurrage_usd in rows where demurrage_paid_by == 'CFS' (an int)."""
    return int(
        sum(
            int(row["demurrage_usd"])
            for row in rows
            if row["demurrage_paid_by"] == "CFS"
        )
    )


def cfs_demurrage_month(rows, scale=7.5):
    """The sample total scaled to a month (the sample is 120 of 900 shipments, so scale = 7.5). Round to whole dollars."""
    return int(round(cfs_demurrage_sample(rows) * scale))


if __name__ == "__main__":
    rows = load_rows("data/declarations_sample.csv")
    print(stage_averages(rows))
    print("median total days:", median_total_days(rows))
    print("incomplete:", share_incomplete(rows), " rejected:", share_rejected(rows))
    print("CFS demurrage, sample:", cfs_demurrage_sample(rows), " per month:", cfs_demurrage_month(rows))