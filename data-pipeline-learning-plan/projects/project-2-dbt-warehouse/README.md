# Project 2: Data Warehouse with dbt

## Overview
Build a dimensional data model using dbt, implementing staging layers, transformations, tests, and documentation.

## Skills Practiced
- dbt project structure
- Data modeling (star schema)
- SQL transformations
- Data testing
- Documentation generation

## Project Requirements

### Data Source
Use e-commerce sample data:
- Customers
- Products
- Orders
- Order items
- Payments

### Layers

#### Staging Layer
- Clean raw data
- Standardize naming conventions
- Cast data types
- Remove duplicates

#### Intermediate Layer
- Join related tables
- Calculate derived fields
- Apply business logic

#### Marts Layer
- `dim_customers` - Customer dimension
- `dim_products` - Product dimension
- `dim_dates` - Date dimension
- `fct_orders` - Order facts
- `fct_sales` - Sales metrics

## Data Model

```
              ┌─────────────┐
              │ dim_dates   │
              └──────┬──────┘
                     │
┌─────────────┐      │      ┌─────────────┐
│dim_customers│──────┼──────│dim_products │
└──────┬──────┘      │      └──────┬──────┘
       │             │             │
       └─────────────┼─────────────┘
                     │
              ┌──────┴──────┐
              │ fct_orders  │
              └─────────────┘
```

## Setup Instructions

1. Set up dbt (see setup guide)
2. Download sample data or create seeds
3. Configure `dbt_project.yml`
4. Build models incrementally

## Project Structure

```
models/
├── staging/
│   ├── stg_customers.sql
│   ├── stg_products.sql
│   ├── stg_orders.sql
│   ├── stg_order_items.sql
│   └── schema.yml
├── intermediate/
│   ├── int_order_products.sql
│   └── int_customer_orders.sql
└── marts/
    ├── core/
    │   ├── dim_customers.sql
    │   ├── dim_products.sql
    │   └── dim_dates.sql
    └── sales/
        ├── fct_orders.sql
        └── fct_sales.sql
```

## Milestones

- [ ] Seed data loaded
- [ ] Staging models created
- [ ] Intermediate models created
- [ ] Dimension tables built
- [ ] Fact tables built
- [ ] Tests passing
- [ ] Documentation generated
- [ ] Pushed to GitHub

## Stretch Goals

- [ ] Add incremental models
- [ ] Create macros for reusable logic
- [ ] Add custom generic tests
- [ ] Implement snapshots for SCD Type 2
- [ ] Add exposures for BI tools
