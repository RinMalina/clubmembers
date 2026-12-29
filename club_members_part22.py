# === Stage 22: Общая сводка ===
# Project: ClubMembers
def summarize_members(members):
    """Формирует сводку по всем участникам клуба.

    Возвращает словарь со следующими ключами:
    - total: общее количество участников
    - by_role: распределение участников по ролям
    - recent: пять самых свежих записей (сортировка по дате вступления)
    """
    total = 0
    by_role = {}
    recent = []

    for member in members:
        total += 1
        role = member.get("role", "unknown")
        by_role[role] = by_role.get(role, 0) + 1
        recent.append(member)

    recent.sort(key=lambda m: m.get("join_date", ""), reverse=True)
    recent = recent[:5]

    return {
        "total": total,
        "by_role": by_role,
        "recent": recent,
    }


def format_summary(summary):
    """Выводит сводку в читаемом виде."""
    if not summary:
        print("Участники не найдены.")
        return

    print("Сводка по участникам клуба")
    print("=" * 30)
    print(f"Всего участников: {summary['total']}")
    print()
    print("Распределение по ролям:")
    for role, count in summary["by_role"].items():
        print(f"  {role}: {count}")
    print()
    print("Самые свежие записи:")
    for member in summary["recent"]:
        print(f"  {member.get('name', 'unknown')} "
              f"({member.get('role', 'unknown')}) "
              f"- {member.get('join_date', 'unknown')}")
