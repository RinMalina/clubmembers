# === Stage 14: Поиск дубликатов ===
# Project: ClubMembers
clubmembers_dedup.py

from typing import Iterable, Optional


def normalize_name(name: Optional[str]) -> str:
    if name is None:
        return ""
    text = name.strip()
    return text.lower()


def normalize_role(role: Optional[str]) -> str:
    if role is None:
        return ""
    return role.strip().lower()


def normalize_join_date(join_date: Optional[str]) -> str:
    if join_date is None:
        return ""
    return join_date.strip().lower()


def normalize_status(status: Optional[str]) -> str:
    if status is None:
        return ""
    return status.strip().lower()


def dedupe_key(member: dict) -> tuple:
    return (
        normalize_name(member.get("name")),
        normalize_role(member.get("role")),
        normalize_join_date(member.get("join_date")),
        normalize_status(member.get("status")),
    )


def find_duplicates(members: Iterable[dict]) -> list[tuple[int, ...]]:
    seen: dict[tuple, int] = {}
    duplicates: list[tuple[int, ...]] = []
    for index, member in enumerate(members):
        key = dedupe_key(member)
        if key in seen:
            duplicates.append((index, seen[key]))
        else:
            seen[key] = index
    return duplicates


def group_duplicate_indices(members: Iterable[dict]) -> dict[tuple, list[int]]:
    seen: dict[tuple, list[int]] = {}
    for index, member in enumerate(members):
        key = dedupe_key(member)
        seen.setdefault(key, []).append(index)
    return {key: indices for key, indices in seen.items() if len(indices) > 1}
