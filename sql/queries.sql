-- Books currently available for borrowing, grouped by category.
SELECT
    category,
    COUNT(*) AS titles,
    SUM(available_copies) AS available_copies
FROM books
WHERE available_copies > 0
GROUP BY category
ORDER BY category;

-- Borrowing history with member and book details.
SELECT
    b.borrowing_id,
    m.first_name || ' ' || m.last_name AS member_name,
    bk.title,
    b.borrow_date,
    b.return_date
FROM borrowings b
JOIN members m ON m.member_id = b.member_id
JOIN books bk ON bk.book_id = b.book_id
ORDER BY b.return_date;

-- Members with late fees, sorted by highest fee.
SELECT
    m.member_id,
    m.first_name || ' ' || m.last_name AS member_name,
    bk.title,
    f.fine_amount,
    f.fine_date
FROM fines f
JOIN members m ON m.member_id = f.member_id
JOIN books bk ON bk.book_id = f.book_id
ORDER BY f.fine_amount DESC;

-- Most borrowed authors in the sample data.
SELECT
    bk.author,
    COUNT(*) AS borrow_count
FROM borrowings b
JOIN books bk ON bk.book_id = b.book_id
GROUP BY bk.author
ORDER BY borrow_count DESC, bk.author;

-- Inventory pressure: titles where available copies are below half of total stock.
SELECT
    title,
    category,
    total_copies,
    available_copies,
    ROUND(available_copies::numeric / NULLIF(total_copies, 0), 2) AS availability_ratio
FROM books
WHERE available_copies < total_copies / 2.0
ORDER BY availability_ratio ASC, title;

-- Member activity summary using the reporting view.
SELECT
    member_name,
    borrow_count,
    reservation_count,
    total_fines
FROM member_borrowing_summary
ORDER BY total_fines DESC, borrow_count DESC;

-- Category performance using the reporting view.
SELECT
    category,
    title_count,
    borrow_count,
    total_copies,
    available_copies
FROM category_performance
ORDER BY borrow_count DESC, category;
