-- Run this file from the repository root with psql.
-- Example:
-- psql -d library_management -f sql/schema.sql
-- psql -d library_management -f sql/load_data.sql

\copy books(book_id, title, author, publisher, publication_date, isbn, category, language, total_copies, available_copies) FROM 'sample_data/book.csv' WITH (FORMAT csv);
\copy members(member_id, first_name, last_name, email, phone_number, address) FROM 'sample_data/members.csv' WITH (FORMAT csv);
\copy borrowings(borrowing_id, book_id, member_id, borrow_date, return_date) FROM 'sample_data/borrowings.csv' WITH (FORMAT csv);
\copy reservations(reservation_id, book_id, member_id, reservation_date) FROM 'sample_data/reservations.csv' WITH (FORMAT csv);
\copy publishers(publisher_id, name, address, phone_number) FROM 'sample_data/publishers.csv' WITH (FORMAT csv);
\copy authors(author_id, first_name, last_name, email, phone_number, address) FROM 'sample_data/authors.csv' WITH (FORMAT csv);
\copy categories(name) FROM 'sample_data/categories.csv' WITH (FORMAT csv);
\copy languages(language_id, name) FROM 'sample_data/languages.csv' WITH (FORMAT csv);
\copy fines(fine_id, member_id, book_id, fine_amount, fine_date) FROM 'sample_data/fine.csv' WITH (FORMAT csv);
