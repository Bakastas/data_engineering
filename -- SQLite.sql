-- SQLite
DROP TABLE IF EXISTS book_summary;

CREATE TABLE book_summary AS
WITH CleanedPrices AS (
    SELECT 
        year,
        CASE 
            WHEN price LIKE '$%' THEN CAST(SUBSTR(price, 2) AS REAL)
            WHEN price LIKE 'ˆ%' THEN CAST(SUBSTR(price, 2) AS REAL) * 1.2
            ELSE CAST(price AS REAL)
        END AS price_in_usd
    FROM books
)
SELECT 
    year AS publication_year,
    COUNT(*) AS book_count,
    ROUND(AVG(price_in_usd), 2) AS average_price_usd
FROM CleanedPrices
GROUP BY year
ORDER BY publication_year DESC;

SELECT * FROM book_summary;