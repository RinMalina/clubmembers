# === Stage 13: Постраничный вывод ===
# Project: ClubMembers
from dataclasses import dataclass, field
from typing import List, Optional, TypeVar

T = TypeVar("T")


@dataclass
class Page:
    items: List[T]
    page: int
    page_size: int
    total: int
    total_pages: int

    def __post_init__(self):
        self.page = max(1, self.page)
        self.page_size = max(1, self.page_size)
        self.total_pages = max(1, -(-self.total // self.page_size))

    @property
    def start_index(self) -> int:
        return (self.page - 1) * self.page_size

    @property
    def end_index(self) -> int:
        return min(self.start_index + self.page_size, self.total)

    def has_previous(self) -> bool:
        return self.page > 1

    def has_next(self) -> bool:
        return self.end_index < self.total

    def to_dict(self) -> dict:
        return {
            "items": self.items,
            "page": self.page,
            "page_size": self.page_size,
            "total": self.total,
            "total_pages": self.total_pages,
            "has_previous": self.has_previous(),
            "has_next": self.has_next(),
        }


def paginate(items: List[T], page: int, page_size: int) -> Page:
    total = len(items)
    start_index = (page - 1) * page_size
    end_index = min(start_index + page_size, total)
    page = max(1, page)
    page_size = max(1, page_size)
    return Page(
        items=items[start_index:end_index],
        page=page,
        page_size=page_size,
        total=total,
        total_pages=-(-total // page_size) if total else 1,
    )


def page_range(page: int, page_size: int, total: int) -> range:
    start_index = (page - 1) * page_size
    return range(start_index, min(start_index + page_size, total))


def get_page_number(current: int, total_pages: int) -> int:
    return max(1, min(current, total_pages))


def format_pagination_html(page: int, page_size: int, total: int) -> str:
    total_pages = max(1, -(-total // page_size))
    page = get_page_number(page, total_pages)
    buttons = ""
    for num in range(1, total_pages + 1):
        marker = "active" if num == page else "inactive"
        buttons += f'<button class="page-nav {marker}" data-page="{num}" '
        buttons += f'disabled="{num != page}">{num}</button> '
    return (
        f'<nav class="pagination">'
        f'<button class="prev" disabled>'
        f'{"&laquo;" if page > 1 else "&hellip;"}</button> '
        f'{buttons}'
        f'<button class="next"'
        f'disabled="{page >= total_pages}">'
        f'{"&raquo;" if page < total_pages else "&hellip;"}</button>'
        f"</nav>"
    )
