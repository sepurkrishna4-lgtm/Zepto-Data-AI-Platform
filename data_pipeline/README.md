# Module 1 — Data Pipeline

## Overview

This module implements an end-to-end catalog data pipeline for the Zepto Data & AI Platform capstone project.

The pipeline scrapes book catalogue data from the public scraping-practice website `books.toscrape.com`, cleans and enriches the data, stores it in a normalized SQLite database, and analyzes it using both SQL and pandas.

## Pipeline Flow

```text
Book catalogue website
        ↓
Web scraping with requests and BeautifulSoup
        ↓
Raw pandas DataFrame
        ↓
Data cleaning and validation
        ↓
Fixed GBP-to-INR conversion
        ↓
Normalized SQLite database
        ↓
SQL queries and pandas analysis
        ↓
SQL JOIN and pandas merge comparison
```

## Data Source

The data is scraped from `books.toscrape.com`, a public website created specifically for web-scraping practice.

The pipeline automatically scrapes the first five paginated pages of the All Products catalogue.

Each page contains approximately 20 books, producing approximately 100 book records. This satisfies the project requirement of at least 60 books across at least three categories.

For every book, the following raw fields are collected:

* Title
* Price in GBP
* Star rating as text
* Availability text
* Category

## Technologies Used

* Python
* Google Colab
* requests
* BeautifulSoup
* pandas
* SQLite
* sqlite3
* pathlib

## Installation

Install the required Python packages:

```bash
pip install requests beautifulsoup4 pandas
```

Python's `sqlite3` and `pathlib` modules are included in the standard Python library and do not require separate installation.

## How to Run

1. Open `01_data_pipeline.ipynb` in Google Colab or Jupyter Notebook.
2. Run all notebook cells from top to bottom.
3. Ensure that internet access is available during the scraping stage.
4. The notebook will automatically:

   * Scrape the first five catalogue pages.
   * Visit individual book pages to collect categories.
   * Clean and validate the scraped data.
   * Convert GBP prices to INR.
   * Create the SQLite database.
   * Insert normalized category and book records.
   * Execute and save the required SQL queries.
   * Compare a SQL JOIN result with a pandas merge result.
5. Review the generated files inside the `data_pipeline` directory.

No manual copying of individual book records is required.

## Data Cleaning Decisions

### Price

The GBP currency symbol and possible encoding characters are removed from the raw price text.

The cleaned value is converted into the numeric `price_gbp` column using `pandas.to_numeric()`.

Invalid numeric values are converted to missing values instead of crashing the pipeline.

### Star Rating

Text ratings are mapped to integer values:

```text
One   → 1
Two   → 2
Three → 3
Four  → 4
Five  → 5
```

The final `rating` column contains integers between 1 and 5.

### Availability

Availability text is converted into the Boolean `in_stock` column:

```text
In stock     → True
Out of stock → False
```

SQLite stores the same values as:

```text
True  → 1
False → 0
```

### Missing and Invalid Values

Median imputation is used for invalid numeric `price_gbp` and `rating` values.

The median is less sensitive to unusually high or low values than the mean.

Rows are dropped when the title, category, or availability cannot be parsed. These fields represent important product identity and business-status information, so inventing replacement values could create misleading records.

## Currency Conversion

The project uses the required fixed baseline rate:

```text
1 GBP = 105.50 INR
```

The conversion formula is:

```text
price_inr = price_gbp × 105.50
```

This is an artificial, project-defined constant for the assignment. It is not a live or historical exchange rate and therefore requires no external API or date reference.

No currency-conversion API is required for the graded pipeline.

## Database Design

The module uses a normalized SQLite database with two related tables.

### Categories Table

```sql
CREATE TABLE categories (
    category_id INTEGER PRIMARY KEY,
    category_name TEXT NOT NULL UNIQUE
);
```

### Books Table

```sql
CREATE TABLE books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    price_gbp REAL NOT NULL,
    price_inr REAL NOT NULL,
    rating INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
    in_stock INTEGER NOT NULL CHECK (in_stock IN (0, 1)),
    category_id INTEGER NOT NULL,
    FOREIGN KEY (category_id)
        REFERENCES categories(category_id)
);
```

The `categories` table stores every category once.

The `books` table stores the corresponding `category_id` instead of repeating category text for every book. This reduces duplication and improves consistency.

Foreign-key enforcement is enabled using:

```sql
PRAGMA foreign_keys = ON;
```

## SQL Queries

The module includes six SQL queries that collectively demonstrate:

* `SELECT`
* `WHERE`
* `AND`
* `ORDER BY`
* `LIMIT`
* `DISTINCT`
* `BETWEEN`
* `IN`
* `INNER JOIN`

The query files and their outputs are stored inside:

```text
data_pipeline/sql_queries/
```

The queries include:

1. Five-star books that are currently in stock.
2. The ten most expensive books.
3. Distinct category names.
4. Books priced between £20 and £30.
5. Books with ratings of 4 or 5.
6. The ten highest-rated books joined with their category names.

## SQL and pandas Comparison

At least two SQL query results are read into pandas DataFrames using `pd.read_sql()`.

The JOIN between the `books` and `categories` tables is also reproduced independently using `pd.merge()`.

Both results use the same:

* Join key
* Columns
* Sorting rules
* Row limit
* Data types

The outputs are validated using:

```python
pandas.testing.assert_frame_equal()
```

The comparison outputs are stored inside:

```text
data_pipeline/comparison_outputs/
```

## Generated Files

```text
data_pipeline/
├── 01_data_pipeline.ipynb
├── README.md
├── cleaned_books.csv
├── categories.csv
├── books_database_ready.csv
├── zepto_books.db
├── sql_queries/
│   ├── all_queries.sql
│   ├── all_query_outputs.txt
│   ├── individual query files
│   └── individual CSV outputs
└── comparison_outputs/
    ├── sql_join_output.csv
    ├── pandas_merge_output.csv
    ├── sql_vs_pandas_comparison.csv
    └── comparison_result.txt
```

## Validation Checks

The notebook verifies that:

* At least 60 books were scraped.
* At least three categories are present.
* No required cleaned columns contain missing values.
* Ratings remain between 1 and 5.
* INR prices use the fixed rate of 105.50.
* Every book has a valid category reference.
* No SQLite foreign-key violations exist.
* At least five SQL queries are included.
* Every required SQL clause is demonstrated.
* The SQL JOIN and pandas merge results match.

## Design Decisions

The first five All Products pages were selected instead of manually choosing three categories. This provides a larger and more varied dataset while still satisfying the category requirement.

Individual book pages are visited because the product cards on the paginated catalogue pages do not directly contain category names.

The database tables are created manually with SQL before using `DataFrame.to_sql()` with `if_exists="append"`. This preserves primary keys, foreign keys, uniqueness rules, and check constraints.

The pipeline can regenerate the SQLite database from scratch by rerunning the notebook.