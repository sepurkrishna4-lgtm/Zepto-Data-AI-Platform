SELECT

    book_id,
    title,
    price_gbp,
    price_inr,
    rating,
    in_stock,
    category_id

FROM books

WHERE rating = 5 AND in_stock = 1;