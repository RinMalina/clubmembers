# === Stage 16: Массовое обновление ===
# Project: ClubMembers
class Member:
    def __init__(self, name, role, join_date, status):
        self.name = name
        self.role = role
        self.join_date = join_date
        self.status = status

    def update(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)

    def __repr__(self):
        return (f"Member(name={self.name!r}, role={self.role!r}, "
                f"join_date={self.join_date!r}, status={self.status!r})")


class ClubMembers:
    def __init__(self):
        self.members = []

    def add_member(self, member):
        self.members.append(member)

    def preview_changes(self, predicate, changes):
        previews = []
        for member in self.members:
            if predicate(member):
                before = dict(name=member.name, role=member.role,
                              join_date=member.join_date, status=member.status)
                after = before.copy()
                after.update(changes(member))
                previews.append((member, before, after))
        return previews

    def apply_changes(self, predicate, changes):
        previews = self.preview_changes(predicate, changes)
        for _, _, after in previews:
            for field, value in after.items():
                setattr(self.members[-1], field, value)
        return previews


def update_inactive_to_paid(members, role="Inactive", status="Paid"):
    def changes(member):
        return {"role": role, "status": status}

    return members.apply_changes(lambda m: m.status == "Unpaid", changes)


def preview_role_change(members, target_role, target_status):
    def changes(member):
        return {"role": target_role, "status": target_status}

    return members.preview_changes(lambda m: m.role == "Member", changes)


def update_by_join_year(members, year, new_status):
    def changes(member):
        return {"status": new_status}

    return members.apply_changes(lambda m: m.join_date.startswith(str(year)), changes)


def update_inactive_to_paid():
    club = ClubMembers()
    club.add_member(Member("Alice", "Member", "2023-05-10", "Unpaid"))
    club.add_member(Member("Bob", "Member", "2022-11-20", "Paid"))
    club.add_member(Member("Carol", "Member", "2024-01-15", "Unpaid"))

    previews = update_inactive_to_paid(club)
    for member, before, after in previews:
        print(f"Updated {member.name}:")
        print(f"  before: {before}")
        print(f"  after:  {after}")
        print()

    for member in club.members:
        print(member)
        print()
