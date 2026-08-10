SELECT

    book_id,
    title,
    price_gbp,
    rating,
    in_stock
FROM books

WHERE rating IN(4,5)
ORDER BY rating DESC, price_gbp DESC;