# Data Engineering – Week 3
## Cinema Data Analytics Project

**Student:** Nurcan Hacıyeva  
**Student ID:** 2026201177  
**Domain:** Cinema / Ticket Sales

## 1. Project Overview

This project focuses on designing a Star Schema data warehouse and performing analytical queries on cinema ticket sales data.

The project uses generated cinema data, DuckDB, Python, SQLAlchemy and analytical SQL.

## 2. Technologies

- Python
- DuckDB
- SQLAlchemy
- Pandas
- SQL
- Git and GitHub

## 3. Database Design

The project follows a Star Schema structure.

**Dimension tables:**
- dim_date
- dim_person
- dim_item
- dim_branch

**Fact table:**
- fact_events

The dim_person table implements Slowly Changing Dimension Type 2 (SCD Type 2).

## 4. Analytical Queries

1. Monthly revenue by branch
2. Top 3 items per month
3. Monthly revenue growth using LAG
4. Never-used items
5. SCD Type 1 vs SCD Type 2 comparison
6. Query performance analysis with EXPLAIN ANALYZE
7. Person version history

## 5. Project Structure

- queries/ – Analytical SQL queries
- screenshots/ – Execution evidence
- src/ – Python source code
- schema.sql – Database schema
- gen_w3.py – Data generator
- requirements.txt – Dependencies
- REPORT.md – Project report
- DECISIONS.md – Design decisions
- AI_USAGE.md – AI usage disclosure

## 6. Security

The project includes an SQL Injection demonstration comparing unsafe string concatenation with safe parameterized queries.

## 7. Conclusion

This project demonstrates practical skills in data warehouse design, data loading, SCD Type 2 implementation, analytical SQL, query optimization and database security.