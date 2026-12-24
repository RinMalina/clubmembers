# === Stage 20: Просмотр истории ===
# Project: ClubMembers
from datetime import date


def format_member_history(member, events):
    lines = []
    lines.append("История участника")
    lines.append("=" * 40)
    lines.append(f"Имя: {member['name']}")
    lines.append(f"Роль: {member['role']}")
    lines.append(f"Статус: {member['status']}")
    lines.append(f"Дата вступления: {member['joined_at']}")
    lines.append("-" * 40)

    if not events:
        lines.append("Событий нет")
        return "\n".join(lines)

    lines.append(f"Событий: {len(events)}")
    for index, event in enumerate(events, start=1):
        lines.append(f"{index}. {event['date']} - {event['description']}")

    return "\n".join(lines)


def print_member_history(member, events):
    print(format_member_history(member, events))
