# === Stage 24: Месячный отчёт ===
# Project: ClubMembers
def month_name(year, month):
    return f"{year}-{month:02d}"


def summarize_payments(payments):
    total = 0
    for p in payments:
        if p["date"] and p["date"]["year"] is not None and p["date"]["month"] is not None:
            total += p["amount"]
    return total


def current_report(year, month, payments, past_payments=None):
    current_key = month_name(year, month)
    past_key = month_name(year, month - 1) if month > 1 else month_name(year - 1, 12)

    current_total = summarize_payments(
        [p for p in payments if p["date"] and p["date"]["key"] == current_key]
    )
    past_total = summarize_payments(
        [p for p in (past_payments or []) if p["date"] and p["date"]["key"] == past_key]
    )

    delta = current_total - past_total
    growth = 0.0 if past_total == 0 else round(delta / past_total * 100, 2)

    return {
        "period": current_key,
        "total": current_total,
        "last_period": past_key,
        "last_total": past_total,
        "delta": delta,
        "growth_percent": growth,
    }
