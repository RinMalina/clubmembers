# === Stage 12: Группировка ===
# Project: ClubMembers
from collections import Counter


def count_by_role(members):
    grouped = Counter(member["role"] for member in members)
    return dict(sorted(grouped.items()))


def summarize_roles(members):
    grouped = Counter(member["role"] for member in members)
    report = []
    for role, count in sorted(grouped.items()):
        report.append({"role": role, "count": count})
    return report


def roles_with_majority(members, threshold):
    grouped = Counter(member["role"] for member in members)
    return [role for role, count in sorted(grouped.items()) if count >= threshold]


if __name__ == "__main__":
    sample = [
        {"name": "Alice", "role": "admin", "join_date": "2024-01-10", "status": "active"},
        {"name": "Bob", "role": "member", "join_date": "2024-02-15", "status": "active"},
        {"name": "Carol", "role": "member", "join_date": "2024-03-20", "status": "inactive"},
        {"name": "Dave", "role": "admin", "join_date": "2024-04-05", "status": "active"},
        {"name": "Eve", "role": "member", "join_date": "2024-05-12", "status": "active"},
    ]

    print("Группировка участников по роли:")
    for role, count in summarize_roles(sample).items():
        print(f"  {role}: {count}")

    print("\nРоли с количеством >= 2:")
    for role in roles_with_majority(sample, 2):
        print(f"  {role}")
