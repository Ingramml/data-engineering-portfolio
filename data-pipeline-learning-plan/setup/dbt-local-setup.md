# Local dbt Environment Setup Guide

This guide helps you set up dbt for learning data transformations.

---

## Option 1: dbt with DuckDB (Easiest - No Database Required!)

DuckDB is an embedded database - perfect for learning dbt without external dependencies.

### Setup

```bash
# 1. Create project directory
mkdir ~/dbt-learning && cd ~/dbt-learning

# 2. Create virtual environment
python -m venv dbt-venv
source dbt-venv/bin/activate  # On Windows: dbt-venv\Scripts\activate

# 3. Install dbt-duckdb
pip install dbt-duckdb

# 4. Initialize dbt project
dbt init my_dbt_project

# When prompted:
# - Enter a name for your project: my_dbt_project
# - Select database: duckdb
```

### Configure profiles.yml

Create/edit `~/.dbt/profiles.yml`:

```yaml
my_dbt_project:
  outputs:
    dev:
      type: duckdb
      path: 'my_dbt_project.duckdb'
      threads: 4
  target: dev
```

---

## Option 2: dbt with PostgreSQL

Good for more realistic database experience.

### Prerequisites
- PostgreSQL installed locally or via Docker

### Start PostgreSQL with Docker

```bash
# Run PostgreSQL container
docker run --name postgres-dbt \
  -e POSTGRES_USER=dbt_user \
  -e POSTGRES_PASSWORD=dbt_password \
  -e POSTGRES_DB=dbt_learn \
  -p 5432:5432 \
  -d postgres:15
```

### Setup dbt

```bash
# 1. Create project directory
mkdir ~/dbt-postgres && cd ~/dbt-postgres

# 2. Create virtual environment
python -m venv dbt-venv
source dbt-venv/bin/activate

# 3. Install dbt-postgres
pip install dbt-postgres

# 4. Initialize project
dbt init my_dbt_project
```

### Configure profiles.yml

```yaml
my_dbt_project:
  outputs:
    dev:
      type: postgres
      host: localhost
      port: 5432
      user: dbt_user
      password: dbt_password
      dbname: dbt_learn
      schema: public
      threads: 4
  target: dev
```

---

## Option 3: dbt Cloud (Free Tier)

Best for learning cloud deployment and collaboration features.

### Setup

1. Go to [cloud.getdbt.com](https://cloud.getdbt.com)
2. Sign up for free account
3. Connect to a data warehouse (Snowflake, BigQuery, etc. have free tiers)
4. Follow the setup wizard

---

## Project Structure

After initialization, your project looks like this:

```
my_dbt_project/
├── dbt_project.yml      # Project configuration
├── models/              # Your SQL transformations
│   └── example/
│       ├── my_first_dbt_model.sql
│       └── schema.yml
├── seeds/               # CSV files to load
├── macros/              # Reusable SQL snippets
├── snapshots/           # Slowly changing dimensions
├── tests/               # Custom tests
└── analyses/            # Ad-hoc queries
```

---

## Your First dbt Models

### Step 1: Create Sample Data

Create `seeds/raw_customers.csv`:

```csv
customer_id,first_name,last_name,email,created_at
1,John,Doe,john@example.com,2024-01-15
2,Jane,Smith,jane@example.com,2024-01-16
3,Bob,Johnson,bob@example.com,2024-01-17
4,Alice,Williams,alice@example.com,2024-01-18
5,Charlie,Brown,charlie@example.com,2024-01-19
```

Create `seeds/raw_orders.csv`:

```csv
order_id,customer_id,order_date,amount,status
1001,1,2024-01-20,99.99,completed
1002,2,2024-01-21,149.50,completed
1003,1,2024-01-22,75.00,completed
1004,3,2024-01-23,200.00,pending
1005,2,2024-01-24,50.00,completed
1006,4,2024-01-25,125.00,cancelled
1007,5,2024-01-26,89.99,completed
1008,1,2024-01-27,175.00,completed
```

Load the seeds:
```bash
dbt seed
```

### Step 2: Create Staging Models

Create `models/staging/stg_customers.sql`:

```sql
-- Staging model for customers
-- Cleans and standardizes raw customer data

with source as (
    select * from {{ ref('raw_customers') }}
),

staged as (
    select
        customer_id,
        lower(trim(first_name)) as first_name,
        lower(trim(last_name)) as last_name,
        lower(trim(email)) as email,
        cast(created_at as date) as created_at
    from source
)

select * from staged
```

Create `models/staging/stg_orders.sql`:

```sql
-- Staging model for orders
-- Cleans and standardizes raw order data

with source as (
    select * from {{ ref('raw_orders') }}
),

staged as (
    select
        order_id,
        customer_id,
        cast(order_date as date) as order_date,
        cast(amount as decimal(10,2)) as amount,
        lower(trim(status)) as status
    from source
)

select * from staged
```

### Step 3: Create Mart Models

Create `models/marts/dim_customers.sql`:

```sql
-- Customer dimension with aggregated order metrics

with customers as (
    select * from {{ ref('stg_customers') }}
),

orders as (
    select * from {{ ref('stg_orders') }}
),

customer_orders as (
    select
        customer_id,
        count(*) as total_orders,
        sum(case when status = 'completed' then 1 else 0 end) as completed_orders,
        sum(case when status = 'completed' then amount else 0 end) as total_revenue,
        min(order_date) as first_order_date,
        max(order_date) as last_order_date
    from orders
    group by customer_id
),

final as (
    select
        c.customer_id,
        c.first_name,
        c.last_name,
        c.email,
        c.created_at,
        coalesce(co.total_orders, 0) as total_orders,
        coalesce(co.completed_orders, 0) as completed_orders,
        coalesce(co.total_revenue, 0) as total_revenue,
        co.first_order_date,
        co.last_order_date,
        case
            when co.total_revenue >= 200 then 'high_value'
            when co.total_revenue >= 100 then 'medium_value'
            else 'low_value'
        end as customer_segment
    from customers c
    left join customer_orders co on c.customer_id = co.customer_id
)

select * from final
```

Create `models/marts/fct_orders.sql`:

```sql
-- Orders fact table with customer details

with orders as (
    select * from {{ ref('stg_orders') }}
),

customers as (
    select * from {{ ref('stg_customers') }}
),

final as (
    select
        o.order_id,
        o.customer_id,
        c.first_name || ' ' || c.last_name as customer_name,
        c.email as customer_email,
        o.order_date,
        o.amount,
        o.status,
        case
            when o.amount >= 150 then 'large'
            when o.amount >= 75 then 'medium'
            else 'small'
        end as order_size
    from orders o
    left join customers c on o.customer_id = c.customer_id
)

select * from final
```

---

## Add Tests and Documentation

Create `models/staging/schema.yml`:

```yaml
version: 2

models:
  - name: stg_customers
    description: "Staged customer data - cleaned and standardized"
    columns:
      - name: customer_id
        description: "Primary key for customers"
        tests:
          - unique
          - not_null
      - name: email
        description: "Customer email address"
        tests:
          - unique
          - not_null

  - name: stg_orders
    description: "Staged order data - cleaned and standardized"
    columns:
      - name: order_id
        description: "Primary key for orders"
        tests:
          - unique
          - not_null
      - name: customer_id
        description: "Foreign key to customers"
        tests:
          - not_null
          - relationships:
              to: ref('stg_customers')
              field: customer_id
      - name: status
        description: "Order status"
        tests:
          - accepted_values:
              values: ['completed', 'pending', 'cancelled']
```

Create `models/marts/schema.yml`:

```yaml
version: 2

models:
  - name: dim_customers
    description: "Customer dimension with order metrics and segmentation"
    columns:
      - name: customer_id
        description: "Primary key"
        tests:
          - unique
          - not_null
      - name: customer_segment
        description: "Customer value segment based on total revenue"
        tests:
          - accepted_values:
              values: ['high_value', 'medium_value', 'low_value']

  - name: fct_orders
    description: "Orders fact table with denormalized customer info"
    columns:
      - name: order_id
        description: "Primary key"
        tests:
          - unique
          - not_null
```

---

## Essential dbt Commands

```bash
# Run all models
dbt run

# Run specific model
dbt run --select stg_customers

# Run models and their dependencies
dbt run --select +dim_customers

# Run tests
dbt test

# Generate documentation
dbt docs generate

# Serve documentation locally
dbt docs serve

# Compile SQL (see generated SQL without running)
dbt compile

# Debug configuration
dbt debug

# Clean compiled files
dbt clean

# Show project dependencies
dbt ls
```

---

## Folder Organization Best Practice

```
models/
├── staging/           # Raw data cleaning
│   ├── schema.yml
│   ├── stg_customers.sql
│   └── stg_orders.sql
├── intermediate/      # Business logic transformations
│   └── int_customer_orders.sql
└── marts/             # Final business-ready tables
    ├── schema.yml
    ├── dim_customers.sql
    └── fct_orders.sql
```

---

## Configure dbt_project.yml

Update `dbt_project.yml` for materialization settings:

```yaml
name: 'my_dbt_project'
version: '1.0.0'

profile: 'my_dbt_project'

model-paths: ["models"]
seed-paths: ["seeds"]
test-paths: ["tests"]
macro-paths: ["macros"]

clean-targets:
  - "target"
  - "dbt_packages"

models:
  my_dbt_project:
    staging:
      +materialized: view
    intermediate:
      +materialized: ephemeral
    marts:
      +materialized: table
```

---

## Next Steps

1. ✅ Set up dbt with DuckDB or PostgreSQL
2. ✅ Load seed data
3. ✅ Create staging models
4. ✅ Create mart models
5. ✅ Add tests and documentation
6. ⬜ Integrate with Airflow (see Airflow + dbt integration guide)
7. ⬜ Deploy to dbt Cloud

---

## Resources

- [Official dbt Docs](https://docs.getdbt.com/)
- [dbt Learn](https://courses.getdbt.com/) - Free official courses
- [dbt Discourse](https://discourse.getdbt.com/) - Community forum
- [dbt Best Practices](https://docs.getdbt.com/best-practices)
