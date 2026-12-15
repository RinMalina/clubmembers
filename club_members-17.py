# === Stage 17: Избранное ===
# Project: ClubMembers
from datetime import date


class ClubMember:
    def __init__(self, name, role, joined_on, status="active"):
        self.name = name
        self.role = role
        self.joined_on = joined_on
        self.status = status
        self.is_favorite = False

    def toggle_favorite(self):
        self.is_favorite = not self.is_favorite

    def mark_favorite(self):
        self.is_favorite = True

    def unmark_favorite(self):
        self.is_favorite = False

    def is_favorited(self):
        return self.is_favorite

    @classmethod
    def create_favorite(cls, name, role, joined_on, status="active"):
        member = cls(name, role, joined_on, status)
        member.is_favorite = True
        return member


def is_favorite(member):
    return member.is_favorite


def toggle_favorite(member):
    member.toggle_favorite()
    return member.is_favorite


def unmark_favorite(member):
    member.unmark_favorite()
    return False


def list_favorites(members):
    favorites = []
    for member in members:
        if member.is_favorite:
            favorites.append(member)
    return favorites


def find_favorite(members, name):
    for member in members:
        if member.is_favorite and member.name == name:
            return member
    return None


def remove_favorite(members, name):
    for index, member in enumerate(members):
        if member.is_favorite and member.name == name:
            members.pop(index)
            return True
    return False


def count_favorites(members):
    return sum(1 for member in members if member.is_favorite)


def sort_by_favorite(members):
    return sorted(members, key=lambda member: (not member.is_favorite, member.name))


def favorite_summary(members):
    total = len(members)
    favorites = count_favorites(members)
    return {
        "total": total,
        "favorites": favorites,
        "percentage": round((favorites / total * 100), 2) if total else 0,
    }


def display_favorites(members):
    favorites = list_favorites(members)
    if not favorites:
        print("Избранных участников нет.")
        return
    print("Избранные участники:")
    for member in favorites:
        print(f"  {member.name} ({member.role})")


def favorite_members(members):
    return list_favorites(members)


def favorite_names(members):
    return [member.name for member in list_favorites(members)]


def favorite_count(members):
    return count_favorites(members)


def favorite_percentage(members):
    return favorite_summary(members)["percentage"]


def favorite_details(members):
    details = []
    for member in list_favorites(members):
        details.append(
            {
                "name": member.name,
                "role": member.role,
                "joined_on": member.joined_on,
                "status": member.status,
            }
        )
    return details
