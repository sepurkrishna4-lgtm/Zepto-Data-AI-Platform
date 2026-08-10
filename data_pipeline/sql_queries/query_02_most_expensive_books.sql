SELECT
     book_id,
    title,
    price_gbp,
    price_inr,
    rating,
    in_stock,
    category_id
FROM books

ORDER BY price_gbp DESC

LIMIT 10;