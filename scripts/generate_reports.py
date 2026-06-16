from __future__ import annotations

import csv
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "sample_data"
REPORT_DIR = ROOT / "reports"


def read_csv(name: str, columns: list[str]) -> list[dict[str, str]]:
    path = DATA_DIR / name
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        return [dict(zip(columns, row)) for row in csv.reader(file)]


def write_csv(name: str, rows: list[dict[str, object]], columns: list[str]) -> None:
    REPORT_DIR.mkdir(exist_ok=True)
    path = REPORT_DIR / name
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    books = read_csv(
        "book.csv",
        [
            "book_id",
            "title",
            "author",
            "publisher",
            "publication_date",
            "isbn",
            "category",
            "language",
            "total_copies",
            "available_copies",
        ],
    )
    members = read_csv(
        "members.csv",
        ["member_id", "first_name", "last_name", "email", "phone_number", "address"],
    )
    borrowings = read_csv(
        "borrowings.csv",
        ["borrowing_id", "book_id", "member_id", "borrow_date", "return_date"],
    )
    reservations = read_csv(
        "reservations.csv",
        ["reservation_id", "book_id", "member_id", "reservation_date"],
    )
    fines = read_csv(
        "fine.csv",
        ["fine_id", "member_id", "book_id", "fine_amount", "fine_date"],
    )

    books_by_id = {book["book_id"]: book for book in books}
    members_by_id = {member["member_id"]: member for member in members}

    borrow_count_by_member = Counter(row["member_id"] for row in borrowings)
    reservation_count_by_member = Counter(row["member_id"] for row in reservations)
    fine_total_by_member: defaultdict[str, Decimal] = defaultdict(Decimal)
    for row in fines:
        fine_total_by_member[row["member_id"]] += Decimal(row["fine_amount"])

    member_summary = []
    for member in members:
        member_id = member["member_id"]
        member_summary.append(
            {
                "member_id": member_id,
                "member_name": f"{member['first_name']} {member['last_name']}",
                "email": member["email"],
                "borrow_count": borrow_count_by_member[member_id],
                "reservation_count": reservation_count_by_member[member_id],
                "total_fines": f"{fine_total_by_member[member_id]:.2f}",
            }
        )
    member_summary.sort(key=lambda row: (Decimal(row["total_fines"]), row["borrow_count"]), reverse=True)
    write_csv(
        "member_borrowing_summary.csv",
        member_summary,
        ["member_id", "member_name", "email", "borrow_count", "reservation_count", "total_fines"],
    )

    inventory_status = []
    for book in books:
        total = int(book["total_copies"])
        available = int(book["available_copies"])
        if available == 0:
            status = "out_of_stock"
        elif available < total / 2:
            status = "low_availability"
        else:
            status = "available"
        inventory_status.append(
            {
                "book_id": book["book_id"],
                "title": book["title"],
                "category": book["category"],
                "total_copies": total,
                "available_copies": available,
                "borrowed_or_reserved_copies": total - available,
                "inventory_status": status,
            }
        )
    inventory_status.sort(key=lambda row: (row["inventory_status"], row["available_copies"], row["title"]))
    write_csv(
        "book_inventory_status.csv",
        inventory_status,
        [
            "book_id",
            "title",
            "category",
            "total_copies",
            "available_copies",
            "borrowed_or_reserved_copies",
            "inventory_status",
        ],
    )

    borrow_count_by_category = Counter(books_by_id[row["book_id"]]["category"] for row in borrowings)
    titles_by_category = Counter(book["category"] for book in books)
    total_copies_by_category: defaultdict[str, int] = defaultdict(int)
    available_copies_by_category: defaultdict[str, int] = defaultdict(int)
    for book in books:
        total_copies_by_category[book["category"]] += int(book["total_copies"])
        available_copies_by_category[book["category"]] += int(book["available_copies"])

    category_rows = []
    for category in sorted(titles_by_category):
        category_rows.append(
            {
                "category": category,
                "title_count": titles_by_category[category],
                "borrow_count": borrow_count_by_category[category],
                "total_copies": total_copies_by_category[category],
                "available_copies": available_copies_by_category[category],
            }
        )
    category_rows.sort(key=lambda row: (row["borrow_count"], row["category"]), reverse=True)
    write_csv(
        "category_performance.csv",
        category_rows,
        ["category", "title_count", "borrow_count", "total_copies", "available_copies"],
    )

    fee_rows = []
    for fine in fines:
        member = members_by_id[fine["member_id"]]
        book = books_by_id[fine["book_id"]]
        fee_rows.append(
            {
                "fine_id": fine["fine_id"],
                "member_name": f"{member['first_name']} {member['last_name']}",
                "title": book["title"],
                "fine_amount": fine["fine_amount"],
                "fine_date": fine["fine_date"],
            }
        )
    fee_rows.sort(key=lambda row: Decimal(row["fine_amount"]), reverse=True)
    write_csv("late_fee_report.csv", fee_rows, ["fine_id", "member_name", "title", "fine_amount", "fine_date"])

    print(f"Generated reports in {REPORT_DIR}")


if __name__ == "__main__":
    main()
