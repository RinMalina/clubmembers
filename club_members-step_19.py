# === Stage 19: История изменений ===
# Project: ClubMembers
import datetime


class MemberHistory:
    def __init__(self):
        self.changes = []

    def record(self, member, field, old_value, new_value):
        self.changes.append({
            'member': member,
            'field': field,
            'old_value': old_value,
            'new_value': new_value,
            'timestamp': datetime.datetime.now().isoformat()
        })

    def get_changes(self, member_id):
        return [
            change for change in self.changes
            if change['member'] == member_id
        ]


def track_change(member_id, field, old_value, new_value):
    history = MemberHistory()
    history.record(member_id, field, old_value, new_value)
    return history


def get_history(member_id):
    history = MemberHistory()
    return history.get_changes(member_id)


def add_history_entry(member_id, field, old_value, new_value):
    history = MemberHistory()
    history.record(member_id, field, old_value, new_value)
    return history.changes


def filter_changes_by_member(changes, member_id):
    return [
        change for change in changes
        if change['member'] == member_id
    ]


def filter_changes_by_field(changes, field):
    return [
        change for change in changes
        if change['field'] == field
    ]


def format_history_entry(change):
    return (
        f"Member {change['member']} - {change['field']}: "
        f"{change['old_value']} -> {change['new_value']} "
        f"at {change['timestamp']}"
    )


def display_history(changes):
    for change in changes:
        print(format_history_entry(change))
