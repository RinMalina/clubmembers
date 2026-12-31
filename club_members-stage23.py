# === Stage 23: Недельный отчёт ===
# Project: ClubMembers
from datetime import date


def render_week_report(members, donations, start):
    if not members:
        return "Отчёт за неделю: участников нет.\n"

    end = start + timedelta(days=6)
    week_start_str = start.isoformat()
    week_end_str = end.isoformat()

    lines = []
    lines.append("=== Неделённый отчёт участников клуба ===")
    lines.append(f"Период: {week_start_str} по {week_end_str}")
    lines.append("")

    header = f"{'Имя':<20}{'Роль':<12}{'Вступил':<12}{'Статус':<12}{'Взносы':<10}"
    lines.append(header)
    lines.append("-" * len(header))

    for member in members:
        member_donations = [
            d for d in donations
            if d.get("member_id") == member["id"]
            and week_start_str <= d["date"].isoformat() <= week_end_str
        ]
        donation_count = len(member_donations)
        total_amount = sum(d.get("amount", 0) for d in member_donations)

        name = member["name"][:20]
        role = member["role"][:12]
        joined = member["joined"].isoformat()[:12]
        status = member["status"][:12]
        donations_str = f"{donation_count} шт."
        if total_amount:
            donations_str += f" ({total_amount} руб.)"

        lines.append(
            f"{name:<20}{role:<12}{joined:<12}{status:<12}{donations_str:<10}"
        )

    active_members = [m for m in members if m["status"] == "активный"]
    lines.append("")
    lines.append(f"Всего участников: {len(members)}")
    lines.append(f"Активных участников: {len(active_members)}")
    lines.append("")
    lines.append("=== Конец отчёта ===")
    return "\n".join(lines)
