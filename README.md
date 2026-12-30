# SmartRetail – End-to-End Data Engineering Pipeline

## Project Overview

SmartRetail is an end-to-end data engineering mini-project that demonstrates how retail data can be collected, stored, cleaned, transformed, and analyzed using AWS services.

The project processes customer, product, and order data to generate useful business insights such as total revenue, top-selling products, and customer spending patterns.

## Objectives

- Build an end-to-end cloud data pipeline.
- Store raw retail data securely in Amazon S3.
- Clean and transform data using AWS Glue and PySpark.
- Perform data analysis using Amazon Athena and SQL.
- Demonstrate PL/SQL concepts using Oracle Live SQL.
- Explore AI-generated business insights using Generative AI.

## Technology Stack

| Technology | Purpose |
|---|---|
| Amazon S3 | Cloud data storage |
| AWS IAM | Access management |
| AWS Glue | ETL processing |
| PySpark | Data cleaning and transformation |
| AWS Glue Data Catalog | Metadata management |
| Amazon Athena | SQL-based analytics |
| Oracle PL/SQL | Stored procedure demonstration |
| Python | Scripting and integration |
| Generative AI | Business insight generation |
| Git & GitHub | Version control |

## Project Architecture

1. Retail CSV files are created and stored in the raw data folder.
2. Data is uploaded to Amazon S3.
3. AWS Glue processes the raw datasets using PySpark.
4. Duplicate and invalid records are removed.
5. Cleaned data is joined and revenue is calculated.
6. Transformed data is stored in S3 in Parquet format.
7. Amazon Athena is used to query the processed data.
8. SQL analytics generate business insights.

## Data Sources

- Customers
- Products
- Orders

## Data Transformation

The AWS Glue ETL job performs:

- Duplicate record removal.
- Data type conversion.
- Invalid quantity filtering.
- Date conversion.
- Joining customer, product, and order datasets.
- Revenue calculation.

Revenue = Quantity × Product Price

## Business Analytics

The project explores:

- Total retail revenue.
- Product-wise sales performance.
- City-wise revenue.
- Customer-wise spending.

## Project Structure

```text
SmartRetail-Data-Pipeline/
│
├── data/
│   └── raw/
├── ingestion/
│   └── upload_to_s3.py
├── transformation/
│   └── retail_etl.py
├── sql/
│   ├── analytics.sql
│   └── retail_plsql.sql
├── genai/
│   └── insights.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Project Status

Core AWS ingestion and ETL pipeline implemented. Athena analytics, PL/SQL demonstration, and Generative AI integration are being developed.

## Learning Outcomes

This project demonstrates practical knowledge of cloud storage, IAM, ETL pipelines, PySpark, SQL analytics, and data engineering workflows using AWS.