# === Stage 18: Смена статуса ===
# Project: ClubMembers
from datetime import date


def change_member_status(member, new_status, reason):
    """Сменить статус участника с проверкой допустимого перехода и записью причины.

    member: объект с полями status, role, joined_on
    new_status: строка, целевой статус
    reason: строка, причина перехода
    Возвращает обновлённого участника или None, если переход запрещён.
    """
    allowed_transitions = {
        "active": {"frozen", "suspended", "graduated", "left", "removed"},
        "frozen": {"suspended", "graduated", "left", "removed"},
        "suspended": {"graduated", "left", "removed"},
        "graduated": set(),
        "left": set(),
        "removed": set(),
    }

    if new_status not in allowed_transitions.get(member.status, set()):
        return None

    member.status = new_status
    member.reason = reason
    member.status_changed_on = date.today()
    return member
