# Orders Dataset Profiling

## Dataset Information

File: olist_orders_dataset.csv

Description:
Contains order lifecycle information from Olist ecommerce platform.

Rows: 99,441
Columns: 8

## Schema

| Column                        | Data Type | Nullable |
| ----------------------------- | --------- | -------- |
| order_id                      | string    | No       |
| customer_id                   | string    | No       |
| order_status                  | string    | No       |
| order_purchase_timestamp      | string    | No       |
| order_approved_at             | string    | Yes      |
| order_delivered_carrier_date  | string    | Yes      |
| order_delivered_customer_date | string    | Yes      |
| order_estimated_delivery_date | string    | No       |

## Data Quality Assessment

### Missing Values

| Column                        | Missing Count |
| ----------------------------- | ------------: |
| order_approved_at             |           160 |
| order_delivered_carrier_date  |         1,783 |
| order_delivered_customer_date |         2,965 |

### Duplicate Records

Number of duplicate rows: 0

### Primary Key Validation

Result:

- Distinct order_id count = 99,441
- Total rows = 99,441

Conclusion:

- order_id is unique and can be used as the primary key.

## Business Rules Investigation

Expected lifecycle:

order_purchase_timestamp
<=
order_approved_at
<=
order_delivered_carrier_date
<=
order_delivered_customer_date

## Findings

### Finding 1

All timestamp columns are stored as string.

Impact:
Date calculations cannot be performed.

Recommendation:
Convert all timestamp columns to datetime.

---

### Finding 2

Missing values detected in delivery-related columns.

Possible Cause:
Orders may be canceled or not yet delivered.

Recommendation:
Investigate relationship with order_status before applying cleaning rules.

Investigation Required:
Analyze order_status distribution for rows where:

- order_approved_at IS NULL
- order_delivered_carrier_date IS NULL
- order_delivered_customer_date IS NULL

## Transform Rules

### Rule 1

Convert:

- order_purchase_timestamp
- order_approved_at
- order_delivered_carrier_date
- order_delivered_customer_date
- order_estimated_delivery_date

to datetime.

### Rule 2

Preserve NULL values until business investigation is completed.

### Rule 3

Create derived metrics:

- approval_time_hours
- delivery_days
- is_late_delivery

## Validation Rules

### Rule 1

order_id must be unique.

### Rule 2

customer_id must exist in customers table.

### Rule 3

order_purchase_timestamp must not be null.

### Rule 4

order_status must belong to:

- delivered
- shipped
- processing
- canceled
- unavailable
- invoiced
- created
- approved
