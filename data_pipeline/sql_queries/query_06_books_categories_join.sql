SELECT
    b.book_id,
    b.title,
    b.price_gbp,
    b.price_inr,
    b.rating,
    b.in_stock,
    b.category_id,
    c.category_name
FROM books AS b
INNER JOIN categories AS c
    ON b.category_id = c.category_id
ORDER BY
    b.rating DESC,
    b.price_gbp DESC,
    b.title ASC
LIMIT 10;