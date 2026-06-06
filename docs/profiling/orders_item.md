# Order Items Dataset Profiling

## Dataset Information

File: olist_order_items_dataset.csv

Description:

Columns: 7
Rows: 112,650

## Schema

| Column              | Data Type | Nullable |
| ------------------- | --------- | -------- |
| order_id            | string    | No       |
| order_item_id       | int64     | No       |
| product_id          | string    | No       |
| seller_id           | string    | No       |
| shipping_limit_date | string    | No       |
| price               | float64   | No       |
| freight_value       | float64   | No       |

## Data Quality Assessment

### Missing Values

No missing value detected

All columns 112,650 non-null row

### Duplicate Records

No duplicating value detected

### Primary Key Validation

composite primary key: (order_id, order_item_id)

## Business Rules Investigation

## Findings

### Finding 1:

Column `shipping_limit_date` is str

Impact:
Date calculations cannot be performed.

Recommendation:
Convert timestamp column `shipping_limit_date` to datetime.

## Transform Rules

### Rule 1:

Convert column `shipping_limit_date` to datatime

## Validation Rules

### Rule 1:

Composite key order_id and order_item_id must be unique

### Rule 2:

order_id must exist in orders table
