SELECT
    book_id,
    title,
    price_gbp,
    price_inr,
    rating
FROM books
WHERE price_gbp BETWEEN 20 AND 30
ORDER BY price_gbp ASC;