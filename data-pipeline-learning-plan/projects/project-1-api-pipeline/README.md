# Project 1: API Data Pipeline with Airflow

## Overview
Build an end-to-end ETL pipeline that extracts data from a public API, transforms it, and loads it into a local database.

## Skills Practiced
- Apache Airflow DAG creation
- API data extraction with Python
- Data transformation
- Database operations
- Error handling and retries

## Project Requirements

### Extract
- Fetch data from [JSONPlaceholder API](https://jsonplaceholder.typicode.com)
- Pull posts, users, and comments endpoints
- Handle API rate limits and errors

### Transform
- Clean and validate data
- Join posts with user information
- Calculate engagement metrics (comments per post)
- Add processing timestamps

### Load
- Store in PostgreSQL database
- Create proper schema with relationships
- Handle incremental updates

## Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Extract   │────▶│  Transform  │────▶│    Load     │
│  (API Call) │     │  (Python)   │     │ (PostgreSQL)│
└─────────────┘     └─────────────┘     └─────────────┘
      │                   │                   │
      ▼                   ▼                   ▼
   Raw JSON          Cleaned DF          Database
```

## Setup Instructions

1. Start Airflow (see setup guide)
2. Start PostgreSQL:
   ```bash
   docker run --name postgres-pipeline \
     -e POSTGRES_USER=pipeline \
     -e POSTGRES_PASSWORD=pipeline123 \
     -e POSTGRES_DB=etl_db \
     -p 5432:5432 \
     -d postgres:15
   ```

3. Install dependencies:
   ```bash
   pip install requests pandas psycopg2-binary sqlalchemy
   ```

## DAG Structure

```
api_etl_pipeline
├── check_api_availability
├── extract_users
├── extract_posts
├── extract_comments
├── transform_data
├── create_tables
└── load_to_database
```

## Milestones

- [ ] Basic DAG runs successfully
- [ ] All three API endpoints extracted
- [ ] Data properly transformed and joined
- [ ] Data loaded to PostgreSQL
- [ ] Error handling implemented
- [ ] Logging added
- [ ] Documentation complete

## Stretch Goals

- [ ] Add data quality checks
- [ ] Implement SLA monitoring
- [ ] Add email alerts on failure
- [ ] Create Airflow variables for config
- [ ] Add unit tests for transform functions
