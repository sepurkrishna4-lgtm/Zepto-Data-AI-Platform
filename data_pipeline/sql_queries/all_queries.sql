-- query_01_five_star_in_stock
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

-- query_02_most_expensive_books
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

-- query_03_distinct_categories
SELECT DISTINCT
    category_name
FROM categories
ORDER BY category_name;

-- query_04_price_between_20_and_30
SELECT
    book_id,
    title,
    price_gbp,
    price_inr,
    rating
FROM books
WHERE price_gbp BETWEEN 20 AND 30
ORDER BY price_gbp ASC;

-- query_05_rating_in_4_and_5
SELECT

    book_id,
    title,
    price_gbp,
    rating,
    in_stock
FROM books

WHERE rating IN(4,5)
ORDER BY rating DESC, price_gbp DESC;

-- query_06_books_categories_join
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

