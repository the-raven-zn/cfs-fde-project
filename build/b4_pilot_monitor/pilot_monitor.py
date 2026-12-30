"""B4 - Monitor the pilot and apply the stop rule (standard library only).

Rows of data/pilot_days_1_to_3.csv: day, shipments_received, went_straight_through, sent_to_a_clerk,
completeness_decisions_overturned_by_a_clerk, declarations_rejected_by_customs_today.
Stop rule: if a clerk overturns more than one in ten completeness decisions on any day, pause and investigate.
Run the tests:  pytest build/b4_pilot_monitor -q
"""
import csv


def load_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def overturn_rate(row):
    """Overturned decisions divided by shipments received that day (0 to 1)."""
    received = int(row["shipments_received"])
    if received == 0:
        return 0.0
    overturned = int(row["completeness_decisions_overturned_by_a_clerk"])
    return overturned / received


def straight_through_rate(row):
    """went_straight_through divided by shipments_received (0 to 1)."""
    received = int(row["shipments_received"])
    if received == 0:
        return 0.0
    straight = int(row["went_straight_through"])
    return straight / received


def stop_day(rows, limit=0.10):
    """Return the first day number (int) where overturn_rate is MORE than `limit`, or None if it never is."""
    for row in rows:
        if overturn_rate(row) > limit:
            return int(row["day"])
    return None


def daily_note(row):
    """Return a one-line text for the sponsor, for example:
    'Day 3: 36 received, 24 straight through (66.7%), 5 overturned (13.9%), 2 rejected by customs.'
    Use one decimal place for both percentages."""
    day = int(row["day"])
    received = int(row["shipments_received"])
    straight = int(row["went_straight_through"])
    overturned = int(row["completeness_decisions_overturned_by_a_clerk"])
    rejected = int(row["declarations_rejected_by_customs_today"])
    straight_pct = straight_through_rate(row) * 100
    overturn_pct = overturn_rate(row) * 100
    return (
        f"Day {day}: {received} received, {straight} straight through ({straight_pct:.1f}%), "
        f"{overturned} overturned ({overturn_pct:.1f}%), {rejected} rejected by customs."
    )


def trend_is_rising(rows):
    """True if the overturn rate is higher every day than the day before."""
    rates = [overturn_rate(row) for row in rows]
    return all(rates[i] > rates[i - 1] for i in range(1, len(rates)))


if __name__ == "__main__":
    rows = load_rows("data/pilot_days_1_to_3.csv")
    for r in rows:
        print(daily_note(r))
    print("stop on day:", stop_day(rows), " rising:", trend_is_rising(rows))
