-- Reusable reporting views for the library management system.

CREATE OR REPLACE VIEW book_inventory_status AS
SELECT
    book_id,
    title,
    author,
    category,
    language,
    total_copies,
    available_copies,
    total_copies - available_copies AS borrowed_or_reserved_copies,
    CASE
        WHEN available_copies = 0 THEN 'out_of_stock'
        WHEN available_copies < total_copies / 2.0 THEN 'low_availability'
        ELSE 'available'
    END AS inventory_status
FROM books;

CREATE OR REPLACE VIEW member_borrowing_summary AS
SELECT
    m.member_id,
    m.first_name || ' ' || m.last_name AS member_name,
    m.email,
    COUNT(DISTINCT b.borrowing_id) AS borrow_count,
    COUNT(DISTINCT r.reservation_id) AS reservation_count,
    COALESCE(SUM(f.fine_amount), 0) AS total_fines
FROM members m
LEFT JOIN borrowings b ON b.member_id = m.member_id
LEFT JOIN reservations r ON r.member_id = m.member_id
LEFT JOIN fines f ON f.member_id = m.member_id
GROUP BY m.member_id, m.first_name, m.last_name, m.email;

CREATE OR REPLACE VIEW late_fee_report AS
SELECT
    f.fine_id,
    m.member_id,
    m.first_name || ' ' || m.last_name AS member_name,
    bk.book_id,
    bk.title,
    f.fine_amount,
    f.fine_date
FROM fines f
JOIN members m ON m.member_id = f.member_id
JOIN books bk ON bk.book_id = f.book_id;

CREATE OR REPLACE VIEW category_performance AS
SELECT
    bk.category,
    COUNT(DISTINCT bk.book_id) AS title_count,
    COUNT(b.borrowing_id) AS borrow_count,
    SUM(bk.total_copies) AS total_copies,
    SUM(bk.available_copies) AS available_copies
FROM books bk
LEFT JOIN borrowings b ON b.book_id = bk.book_id
GROUP BY bk.category;
