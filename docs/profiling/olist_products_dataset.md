# olist_products_dataset

## Dataset Summary

| Metric          |  Value |
| --------------- | -----: |
| Rows            | 32,951 |
| Columns         |      9 |
| Missing Columns |      8 |
| Duplicate Rows  |      0 |

---

## Schema

| Column Name                | Data Type | Nullable |
| :------------------------- | :-------- | :------- |
| product_id                 | str       | No       |
| product_category_name      | str       | Yes      |
| product_name_lenght        | float64   | Yes      |
| product_description_lenght | float64   | Yes      |
| product_photos_qty         | float64   | Yes      |
| product_weight_g           | float64   | Yes      |
| product_length_cm          | float64   | Yes      |
| product_height_cm          | float64   | Yes      |
| product_width_cm           | float64   | Yes      |

---

## Missing Values

| Column                     | Missing | Missing % |
| :------------------------- | ------: | :-------- |
| product_category_name      |     610 | 1.9%      |
| product_name_lenght        |     610 | 1.9%      |
| product_description_lenght |     610 | 1.9%      |
| product_photos_qty         |     610 | 1.9%      |
| product_weight_g           |       2 | 0.0%      |
| product_length_cm          |       2 | 0.0%      |
| product_height_cm          |       2 | 0.0%      |
| product_width_cm           |       2 | 0.0%      |

---

## Unique Values

| Column                     | Unique Values |
| :------------------------- | ------------: |
| product_id                 |         32951 |
| product_category_name      |            73 |
| product_name_lenght        |            66 |
| product_description_lenght |          2960 |
| product_photos_qty         |            19 |
| product_weight_g           |          2204 |
| product_length_cm          |            99 |
| product_height_cm          |           102 |
| product_width_cm           |            95 |

---

## Numeric Statistics

| Column                     |    Mean |     Std | Min | 25% | 50% |  75% |   Max |
| :------------------------- | ------: | ------: | --: | --: | --: | ---: | ----: |
| product_name_lenght        |   48.48 |   10.25 |   5 |  42 |  51 |   57 |    76 |
| product_description_lenght |   771.5 |  635.12 |   4 | 339 | 595 |  972 |  3992 |
| product_photos_qty         |    2.19 |    1.74 |   1 |   1 |   1 |    3 |    20 |
| product_weight_g           | 2276.47 | 4282.04 |   0 | 300 | 700 | 1900 | 40425 |
| product_length_cm          |   30.82 |   16.91 |   7 |  18 |  25 |   38 |   105 |
| product_height_cm          |   16.94 |   13.64 |   2 |   8 |  13 |   21 |   105 |
| product_width_cm           |    23.2 |   12.08 |   6 |  15 |  20 |   30 |   118 |

---

## Categorical Statistics

| Column                | Unique | Top                              | Frequency |
| :-------------------- | -----: | :------------------------------- | --------: |
| product_id            |  32951 | 1e9e8ef04dbcff4541ed26657ea517e5 |         1 |
| product_category_name |     73 | cama_mesa_banho                  |      3029 |

---

## Findings

- 8 columns contain missing values.
- product_category_name has 610 missing values (1.90%).
- product_name_lenght has 610 missing values (1.90%).
- product_description_lenght has 610 missing values (1.90%).
- product_photos_qty has 610 missing values (1.90%).
- product_weight_g has 2 missing values (0.00%).
- product_length_cm has 2 missing values (0.00%).
- product_height_cm has 2 missing values (0.00%).
- product_width_cm has 2 missing values (0.00%).
- No duplicate rows detected.
- Primary key appears to be unique.

---

## Recommendations

- Investigate missing values before loading into the warehouse.
