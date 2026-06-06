# Orders Dataset Profiling

## Dataset Information

File: olist_customers_dataset.csv

Description:
Contains customer information.

Rows: 99,441
Columns: 5

## Schema

| Column                   | Data Type | Nullable |
| ------------------------ | --------- | -------- |
| customer_id              | string    | No       |
| customer_unique_id       | string    | No       |
| customer_zip_code_prefix | int64     | No       |
| customer_city            | string    | No       |
| customer_state           | string    | No       |

## Data Quality Assessment

### Missing Values

No missing values detected.

All columns have 99,441 non-null records.

### Duplicate Records

Number of duplicate rows: 0

### Primary Key Validation

Result:

- Distinct customer_id count = 99,441
- Total rows = 99,441

Conclusion:

- customer_id is a primary key.

## Findings

### Finding 1

Finding:
customer_unique_id is not unique.
A single customer may have multiple customer_id values.

Possible explanation:
Each order creates a new customer record while customer_unique_id identifies the real customer.

## Transform Rules

### Rule 1

Trim leading and trailing spaces in text columns.

### Rule 2

Convert customer_state to uppercase.

### Rule 3

Validate customer_zip_code_prefix range.

### Rule 4

Create customer dimension schema for analytics.

## Validation Rules

### Rule 1

customer_id must be unique.

### Rule 2

customer_state must belong to known Brazilian state codes.
