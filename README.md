# Library Management Database and Reporting System

A PostgreSQL database and reporting project for a library management system. The project models books, members, borrowings, reservations, fines, authors, publishers, categories, and languages, using sample data from a university database management assignment.

## Project Goals

- Design a relational schema for a library management workflow.
- Implement primary keys, foreign keys, uniqueness constraints, and basic data quality checks.
- Load sample CSV data into PostgreSQL.
- Run business queries for borrowing history, late fees, inventory availability, and category-level reporting.
- Generate CSV reports with Python for portfolio-friendly outputs.

## Tech Stack

- PostgreSQL
- SQL
- CSV sample data
- Python standard library
- Docker Compose (optional)

## Repository Structure

```text
.
├── sql/
│   ├── schema.sql
│   ├── load_data.sql
│   ├── views.sql
│   └── queries.sql
├── scripts/
│   └── generate_reports.py
├── reports/
│   ├── book_inventory_status.csv
│   ├── category_performance.csv
│   ├── late_fee_report.csv
│   └── member_borrowing_summary.csv
├── docker-compose.yml
├── sample_data/
│   ├── authors.csv
│   ├── book.csv
│   ├── borrowings.csv
│   ├── categories.csv
│   ├── categorys.csv
│   ├── fine.csv
│   ├── languages.csv
│   ├── members.csv
│   ├── publishers.csv
│   └── reservations.csv
└── screenshots/
    ├── borrowing-history-query.png
    ├── categories-query.png
    └── late-fees-query.png
```

## How To Run

Option A: use an existing PostgreSQL installation.

Create a PostgreSQL database:

```bash
createdb library_management
```

Create tables:

```bash
psql -d library_management -f sql/schema.sql
```

Load sample data:

```bash
psql -d library_management -f sql/load_data.sql
psql -d library_management -f sql/views.sql
```

Run analysis queries:

```bash
psql -d library_management -f sql/queries.sql
```

Option B: start PostgreSQL with Docker Compose.

```bash
docker compose up -d
```

Then run the SQL files:

```bash
psql -h localhost -U postgres -d library_management -f sql/schema.sql
psql -h localhost -U postgres -d library_management -f sql/load_data.sql
psql -h localhost -U postgres -d library_management -f sql/views.sql
psql -h localhost -U postgres -d library_management -f sql/queries.sql
```

The default Docker password is `postgres`.

Generate CSV reports without a database connection:

```bash
python scripts/generate_reports.py
```

The generated files are written to `reports/`.

## ER Diagram

The diagram shows the operational relationships and conceptual lookup relationships used in the project. The current implementation keeps `category`, `language`, `author`, and `publisher` as text fields in `books` to match the original coursework data; a future normalization step could replace those fields with foreign-key IDs.

```mermaid
erDiagram
    BOOKS ||--o{ BORROWINGS : "is borrowed in"
    MEMBERS ||--o{ BORROWINGS : "borrows"
    BOOKS ||--o{ RESERVATIONS : "is reserved in"
    MEMBERS ||--o{ RESERVATIONS : "reserves"
    BOOKS ||--o{ FINES : "has fine for"
    MEMBERS ||--o{ FINES : "pays"
    CATEGORIES ||--o{ BOOKS : "classifies"
    LANGUAGES ||--o{ BOOKS : "describes"
    AUTHORS ||--o{ BOOKS : "writes"
    PUBLISHERS ||--o{ BOOKS : "publishes"

    BOOKS {
        integer book_id PK
        text title
        text author
        text publisher
        date publication_date
        text isbn
        text category
        text language
        integer total_copies
        integer available_copies
    }

    MEMBERS {
        integer member_id PK
        text first_name
        text last_name
        text email
        text phone_number
        text address
    }

    BORROWINGS {
        integer borrowing_id PK
        integer book_id FK
        integer member_id FK
        date borrow_date
        date return_date
    }

    RESERVATIONS {
        integer reservation_id PK
        integer book_id FK
        integer member_id FK
        date reservation_date
    }

    FINES {
        integer fine_id PK
        integer member_id FK
        integer book_id FK
        decimal fine_amount
        date fine_date
    }

    CATEGORIES {
        integer category_id PK
        text name
    }

    LANGUAGES {
        integer language_id PK
        text name
    }

    AUTHORS {
        integer author_id PK
        text first_name
        text last_name
        text email
    }

    PUBLISHERS {
        integer publisher_id PK
        text name
        text address
        text phone_number
    }
```

## Example Queries

The project includes queries for:

- available books grouped by category
- borrowing history with member and book details
- members with late fees
- most borrowed authors
- inventory pressure based on available copies
- member borrowing summaries
- category-level performance

## Reporting Views

The project includes reusable SQL views:

- `book_inventory_status`
- `member_borrowing_summary`
- `late_fee_report`
- `category_performance`

## Generated Reports

The Python script produces four report files:

- `reports/member_borrowing_summary.csv`
- `reports/book_inventory_status.csv`
- `reports/category_performance.csv`
- `reports/late_fee_report.csv`

## Output Screenshots

Borrowing history query:

![Borrowing history query](screenshots/borrowing-history-query.png)

Late fees query:

![Late fees query](screenshots/late-fees-query.png)

Categories query:

![Categories query](screenshots/categories-query.png)

## Notes

- The original coursework file used the table name `categorys`; the cleaned schema uses the standard name `categories`.
- `sample_data/categories.csv` is a cleaned one-column version of the original `categorys.csv`, which contains an empty leading field.
- The sample data is intentionally small and meant for schema demonstration, query practice, and portfolio presentation.
- Screenshots document the original PostgreSQL coursework output.

## Portfolio Summary

Designed a PostgreSQL-based library management database with normalized tables, constraints, sample data imports, analytical SQL views, and Python-generated reports for borrowing history, late fees, reservations, and inventory availability.
