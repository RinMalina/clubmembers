# === Stage 15: Слияние записей ===
# Project: ClubMembers
def merge_records(first, second, winner_selector):
    """Объединяет две записи участника, выбирая победителя для каждого поля.

    winner_selector — callable, принимающий (значение_из_первой_записи,
    значение_из_второй_записи) и возвращающий выбранное значение.
    """
    fields = list(first) + list(second)
    merged = {}
    for field in fields:
        value_first = first.get(field)
        value_second = second.get(field)
        if value_first is None and value_second is None:
            merged[field] = None
        elif value_first is None:
            merged[field] = value_second
        elif value_second is None:
            merged[field] = value_first
        else:
            merged[field] = winner_selector(value_first, value_second)
    return merged


def merge_members(first, second, name_selector, role_selector, join_date_selector, status_selector):
    """Объединяет двух участников с индивидуальным выбором победителя для каждого поля."""
    return merge_records(
        first,
        second,
        {
            "name": name_selector,
            "role": role_selector,
            "join_date": join_date_selector,
            "status": status_selector,
        },
    )


def select_latest_join_date(first_join_date, second_join_date):
    """Выбирает более позднюю дату вступления."""
    return max(first_join_date, second_join_date)


def select_most_important_role(first_role, second_role):
    """Выбирает роль с более высоким приоритетом (чем выше число, тем важнее)."""
    role_priority = {"member": 1, "moderator": 2, "admin": 3, "founder": 4}
    first_priority = role_priority.get(first_role, 0)
    second_priority = role_priority.get(second_role, 0)
    if first_priority > second_priority:
        return first_role
    if second_priority > first_priority:
        return second_role
    return second_role


def select_status(first_status, second_status):
    """Выбирает активный статус, если хотя бы один из них активен."""
    active_statuses = {"active", "pending"}
    if first_status in active_statuses:
        return first_status
    if second_status in active_statuses:
        return second_status
    return second_status


if __name__ == "__main__":
    member_a = {
        "name": "Анна",
        "role": "member",
        "join_date": "2023-01-15",
        "status": "active",
    }
    member_b = {
        "name": "Борис",
        "role": "admin",
        "join_date": "2022-06-01",
        "status": "inactive",
    }
    merged = merge_members(
        member_a,
        member_b,
        name_selector=select_latest_join_date,
        role_selector=select_most_important_role,
        join_date_selector=select_latest_join_date,
        status_selector=select_status,
    )
    print(merged)
