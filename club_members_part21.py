# === Stage 21: Должники ===
# Project: ClubMembers
def find_overdue_contributions(members, today=None):
    """Находит участников с просроченными взносами.

    Возвращает список кортежей (имя, роль, дата_просрочки) для участников,
    у которых есть взносы с датой оплаты, наступившей, но не прошедшей.
    """
    if today is None:
        from datetime import date
        today = date.today()

    overdue = []
    for member in members:
        name = member.get("name")
        role = member.get("role")
        payments = member.get("payments", [])

        for payment in payments:
            due_date = payment.get("due_date")
            paid_date = payment.get("paid_date")

            if due_date is None:
                continue
            if paid_date is not None:
                continue

            due = _parse_date(due_date)
            if due is None:
                continue

            if due > today:
                continue

            overdue.append((name, role, due.isoformat()))

    overdue.sort(key=lambda item: item[2])
    return overdue


def _parse_date(value):
    """Парсит дату из строки в объект date.

    Поддерживает форматы "YYYY-MM-DD" и "YYYY-MM-DD HH:MM:SS".
    """
    if value is None:
        return None

    text = str(value).strip()
    if not text:
        return None

    for separator in (" ", "T"):
        if separator in text:
            text = text.split(separator, 1)[0]
            break

    try:
        from datetime import date
        return date.fromisoformat(text)
    except ValueError:
        return None


if __name__ == "__main__":
    sample_members = [
        {
            "name": "Анна",
            "role": "vip",
            "joined": "2023-01-15",
            "status": "active",
            "payments": [{"due_date": "2024-06-01"}],
        },
        {
            "name": "Борис",
            "role": "member",
            "joined": "2022-05-20",
            "status": "active",
            "payments": [
                {"due_date": "2024-01-01", "paid_date": "2024-01-05"},
                {"due_date": "2024-07-15"},
            ],
        },
        {
            "name": "Вика",
            "role": "member",
            "joined": "2021-11-01",
            "status": "inactive",
            "payments": [],
        },
    ]

    results = find_overdue_contributions(sample_members)
    for name, role, due in results:
        print(f"{name} ({role}) просрочено: {due}")
