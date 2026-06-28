# Products Dataset Profiling

## Dataset Information

File: olist_products_dataset.csv

Description:
Contains product information

Rows: 32,951
Columns: 9

## Schema

| Column                     | Data Type | Non-Null Count | Nullable |
| -------------------------- | --------- | -------------: | -------- |
| product_id                 | string    |         32,951 | No       |
| product_category_name      | string    |         32,341 | Yes      |
| product_name_lenght        | float64   |         32,341 | Yes      |
| product_description_lenght | float64   |         32,341 | Yes      |
| product_photos_qty         | float64   |         32,341 | Yes      |
| product_weight_g           | float64   |         32,949 | Yes      |
| product_length_cm          | float64   |         32,949 | Yes      |
| product_height_cm          | float64   |         32,949 | Yes      |
| product_width_cm           | float64   |         32,949 | Yes      |

## Data Quality Assessment

### Missing Values

| Column                     | Missing | Missing Rate | Severity |
| -------------------------- | ------: | -----------: | -------- |
| product_category_name      |     610 |        1.85% | Warning  |
| product_name_lenght        |     610 |        1.85% | Warning  |
| product_description_lenght |     610 |        1.85% | Warning  |
| product_photos_qty         |     610 |        1.85% | Warning  |
| product_weight_g           |       2 |        0.01% | Low      |
| product_length_cm          |       2 |        0.01% | Low      |
| product_height_cm          |       2 |        0.01% | Low      |
| product_width_cm           |       2 |        0.01% | Low      |

### Unqiue value

| Column                     | Unique Values | Assessment                                |
| -------------------------- | ------------: | ----------------------------------------- |
| product_id                 |        32,951 | Unique identifier (Primary Key candidate) |
| product_category_name      |            73 | Low-cardinality categorical attribute     |
| product_name_lenght        |            66 | Limited numeric variation                 |
| product_description_lenght |         2,960 | High-cardinality numeric attribute        |
| product_photos_qty         |            19 | Expected discrete numeric attribute       |
| product_weight_g           |         2,204 | Continuous numeric attribute              |
| product_length_cm          |            99 | Continuous numeric attribute              |
| product_height_cm          |           102 | Continuous numeric attribute              |
| product_width_cm           |            95 | Continuous numeric attribute              |

### Duplicate

| Check                | Result |
| -------------------- | ------ |
| Duplicate Rows       | 0      |
| Duplicate product_id | 0      |

--> Assessment

No duplicate records were detected.
`product_id` can safely be used as the primary key.

### Primary Key Validation

- product_id

### Descriptive Statistics

| Column                     | Min |  Q1 | Median |    Mean |   Q3 |   Max |
| -------------------------- | --: | --: | -----: | ------: | ---: | ----: |
| product_name_lenght        |   5 |  42 |     51 |   48.48 |   57 |    76 |
| product_description_lenght |   4 | 339 |    595 |  771.50 |  972 |  3992 |
| product_photos_qty         |   1 |   1 |      1 |    2.19 |    3 |    20 |
| product_weight_g           |   0 | 300 |    700 | 2276.47 | 1900 | 40425 |
| product_length_cm          |   7 |  18 |     25 |   30.82 |   38 |   105 |
| product_height_cm          |   2 |   8 |     13 |   16.94 |   21 |   105 |
| product_width_cm           |   6 |  15 |     20 |   23.20 |   30 |   118 |

--> Assessment

- No negative values were detected in any numeric column.
- Product dimensions fall within reasonable ranges.
- Product weights show a right-skewed distribution (mean = 2,276 g, median = 700 g), indicating a small number of very heavy products.
- Products with weight equal to **0 g** should be validated against business rules.
- The maximum weight (**40,425 g**) appears significantly larger than the median and should be verified to ensure it represents legitimate products rather than data-entry errors.

The numeric columns exhibit reasonable statistical distributions based on summary statistics.

No obvious anomalies (e.g., negative dimensions or negative weights) were identified from descriptive statistics alone.

However, the following observations require further validation against business rules:

- `product_weight_g` contains records with weight equal to 0 g.
- The maximum product weight (40,425 g) should be verified to ensure it represents legitimate heavy products rather than data-entry errors.
- The distribution of product weights is highly right-skewed (mean: 2,276 g vs median: 700 g), indicating the presence of relatively heavy products.

## Findings

## Validation Rules

### Rule 1:

- product_name_lenght > 0

### Rule 2:

- product_name_lenght > 0

### Rule 3:

- product_name_lenght > 0

### Rule 4:

- product_name_lenght > 0
