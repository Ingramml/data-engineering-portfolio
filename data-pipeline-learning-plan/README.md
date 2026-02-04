# Data Pipeline Automation Learning Plan

**Goal:** Master data pipeline automation skills for job readiness
**Level:** Intermediate | **Time Commitment:** 5-10 hours/week
**Duration:** ~5 months

---

## Course Links & Resources

### Phase 1: Apache Airflow

| Resource | Platform | Link |
|----------|----------|------|
| ETL and Data Pipelines with Shell, Airflow and Kafka | Coursera (IBM) | [Course Link](https://www.coursera.org/learn/etl-and-data-pipelines-shell-airflow-kafka) |
| IBM Data Engineering Professional Certificate | Coursera | [Certificate Link](https://www.coursera.org/professional-certificates/ibm-data-engineer) |
| Apache Airflow Best Practices | Packt | [Book Link](https://www.packtpub.com/en-us/product/apache-airflow-best-practices-9781805129332) |
| Data Pipelines with Apache Airflow (2nd Ed) | Manning | [Book Link](https://www.manning.com/books/data-pipelines-with-apache-airflow-second-edition) |

### Phase 2: dbt

| Resource | Platform | Link |
|----------|----------|------|
| Data Modeling, Transformation, and Serving | Coursera (DeepLearning.AI) | [Course Link](https://www.coursera.org/learn/data-modeling-transformation-serving) |
| Data Engineering with dbt | Packt | [Book Link](https://www.packtpub.com/en-us/product/data-engineering-with-dbt-9781803246284) |
| dbt Analytics Engineer Certification | dbt Labs | [Certification Link](https://www.getdbt.com/certifications/analytics-engineer-certification-exam) |
| Introduction to dbt | DataCamp | [Course Link](https://www.datacamp.com/courses/introduction-to-dbt) |

### Phase 3: Cloud

| Resource | Platform | Link |
|----------|----------|------|
| GCP Data Engineer Professional Certificate | Coursera (Google) | [Certificate Link](https://www.coursera.org/professional-certificates/gcp-data-engineering) |
| Professional Data Engineer Certification | Google Cloud | [Certification Link](https://cloud.google.com/learn/certification/data-engineer) |

---

## Week-by-Week Checklist

### PHASE 1: AIRFLOW FOUNDATIONS (Weeks 1-6)

#### Week 1: Introduction to Data Pipelines
- [X] **Mon-Wed (3 hrs):** Start Coursera IBM course - Module 1: Data Processing Techniques
- [X] **Thu-Fri (2 hrs):** Read Packt Airflow book - Chapters 1-2 (Introduction & Core Concepts)
- [X] **Sat (2 hrs):** Set up local development environment (see setup guide below)
- [X] **Sun (1 hr):** Review & take notes

#### Week 2: ETL Fundamentals
- [X] **Mon-Wed (3 hrs):** Coursera - Module 2: ETL & ELT Processes
- [X] **Thu-Fri (2 hrs):** Packt book - Chapter 3 (Components of Airflow)
- [ ] **Sat (2 hrs):** Write your first DAG - "Hello World" pipeline
- [ ] **Sun (1 hr):** Document what you learned in a blog post or notes

#### Week 3: Airflow Architecture
- [ ] **Mon-Wed (3 hrs):** Coursera - Module 3: Apache Airflow Introduction
- [ ] **Thu-Fri (2 hrs):** Packt book - Chapter 4 (DAG Authoring)
- [ ] **Sat (2 hrs):** Project: Build DAG that extracts data from a public API
- [ ] **Sun (1 hr):** Review Airflow UI, explore logs and task states

#### Week 4: Operators & Tasks
- [ ] **Mon-Wed (3 hrs):** Coursera - Module 4: Building Data Pipelines with Airflow
- [ ] **Thu-Fri (2 hrs):** Packt book - Chapter 5 (Connecting to External Sources)
- [ ] **Sat (2 hrs):** Project: Add transformation step to your pipeline
- [ ] **Sun (1 hr):** Practice debugging failed DAGs

#### Week 5: Scheduling & Monitoring
- [ ] **Mon-Wed (3 hrs):** Coursera - Continue Airflow modules
- [ ] **Thu-Fri (2 hrs):** Packt book - Chapters 10-11 (Deployment & Monitoring)
- [ ] **Sat (2 hrs):** Project: Add scheduling and error handling to pipeline
- [ ] **Sun (1 hr):** Explore Airflow connections and variables

#### Week 6: Kafka Basics & Phase 1 Project
- [ ] **Mon-Wed (3 hrs):** Coursera - Kafka module & final project
- [ ] **Thu-Fri (2 hrs):** Packt book - Chapters 6-9 (Optional: Plugins, Providers & Advanced Use Cases)
- [ ] **Sat (3 hrs):** **MILESTONE PROJECT:** Complete API → Transform → Database pipeline
- [ ] **Sun (1 hr):** Push project to GitHub with documentation

**Phase 1 Deliverables:**
- [ ] Coursera course certificate
- [ ] GitHub repo with working Airflow pipeline
- [ ] Personal notes/blog on Airflow fundamentals

---

### PHASE 2: DBT FOR TRANSFORMATIONS (Weeks 7-10)

#### Week 7: dbt Introduction
- [ ] **Mon-Wed (3 hrs):** Coursera - Data Modeling course - Module 1
- [ ] **Thu-Fri (2 hrs):** Packt dbt book - Chapters 1-2 (SQL Basics & dbt Cloud Setup)
- [ ] **Sat (2 hrs):** Set up dbt locally with DuckDB or PostgreSQL
- [ ] **Sun (1 hr):** Create your first dbt model

#### Week 8: Data Modeling with dbt
- [ ] **Mon-Wed (3 hrs):** Coursera - Continue data modeling course
- [ ] **Thu-Fri (2 hrs):** Packt dbt book - Chapters 3-5 (Data Modeling & Transformations)
- [ ] **Sat (2 hrs):** Project: Build staging and mart layers
- [ ] **Sun (1 hr):** Practice dbt run, test, and docs commands

#### Week 9: Testing & Documentation
- [ ] **Mon-Wed (3 hrs):** Coursera - Transformation techniques
- [ ] **Thu-Fri (2 hrs):** Packt dbt book - Chapters 8-9 (Data Consistency & Reliability)
- [ ] **Sat (2 hrs):** Add tests and documentation to your models
- [ ] **Sun (1 hr):** Generate and explore dbt docs

#### Week 10: dbt + Airflow Integration
- [ ] **Mon-Wed (3 hrs):** Research dbt + Airflow integration patterns
- [ ] **Thu-Fri (2 hrs):** Packt dbt book - Chapters 6-7, 12 (Maintainable Code, Dimensional Data & Deployment)
- [ ] **Sat (3 hrs):** **MILESTONE PROJECT:** Integrate dbt into your Airflow pipeline
- [ ] **Sun (1 hr):** Update GitHub repo with dbt integration

**Phase 2 Deliverables:**
- [ ] Working dbt project with tests and docs
- [ ] Airflow + dbt integrated pipeline
- [ ] Updated GitHub portfolio

---

### PHASE 3: CLOUD INTEGRATION (Weeks 11-15)

#### Week 11: Cloud Fundamentals
- [ ] **Mon-Wed (3 hrs):** Coursera GCP - Course 1: Data Lakes & Warehouses
- [ ] **Thu-Fri (2 hrs):** Set up GCP free tier account
- [ ] **Sat (2 hrs):** Explore BigQuery basics
- [ ] **Sun (1 hr):** Review cloud data architecture concepts

#### Week 12: BigQuery & Cloud Storage
- [ ] **Mon-Wed (3 hrs):** Coursera GCP - Course 2: Building Batch Data Pipelines
- [ ] **Thu-Fri (2 hrs):** Practice BigQuery SQL queries
- [ ] **Sat (2 hrs):** Project: Load data into BigQuery
- [ ] **Sun (1 hr):** Explore GCS (Google Cloud Storage)

#### Week 13: Cloud Composer (Managed Airflow)
- [ ] **Mon-Wed (3 hrs):** Coursera GCP - Continue building pipelines
- [ ] **Thu-Fri (2 hrs):** Study Cloud Composer documentation
- [ ] **Sat (2 hrs):** Deploy simple DAG to Cloud Composer (if budget allows)
- [ ] **Sun (1 hr):** Compare local Airflow vs Cloud Composer

#### Week 14: Dataflow & Streaming
- [ ] **Mon-Wed (3 hrs):** Coursera GCP - Streaming data processing
- [ ] **Thu-Fri (2 hrs):** Explore Dataflow concepts
- [ ] **Sat (2 hrs):** Project: Build streaming pipeline concept
- [ ] **Sun (1 hr):** Review real-time vs batch processing trade-offs

#### Week 15: Cloud Project & Certification Prep
- [ ] **Mon-Wed (3 hrs):** Coursera - Exam preparation course
- [ ] **Thu-Fri (2 hrs):** Practice exam questions
- [ ] **Sat (3 hrs):** **MILESTONE PROJECT:** Deploy full pipeline to GCP
- [ ] **Sun (1 hr):** Document cloud architecture decisions

**Phase 3 Deliverables:**
- [ ] GCP Data Engineering certificate (Coursera)
- [ ] Cloud-deployed pipeline
- [ ] Architecture diagram for portfolio

---

### PHASE 4: PORTFOLIO & JOB PREP (Weeks 16-20)

#### Week 16: AI-Enhanced Pipeline (Differentiator!)
- [ ] **Mon-Wed (3 hrs):** Learn Anthropic Claude API basics
- [ ] **Thu-Fri (2 hrs):** Design Claude integration for your pipeline
- [ ] **Sat (3 hrs):** Build pipeline with Claude for data enrichment/analysis
- [ ] **Sun (1 hr):** Document the AI integration

#### Week 17: Portfolio Polish
- [ ] **Mon-Wed (3 hrs):** Clean up all GitHub repos
- [ ] **Thu-Fri (2 hrs):** Write detailed READMEs for each project
- [ ] **Sat (2 hrs):** Create architecture diagrams
- [ ] **Sun (1 hr):** Set up GitHub profile README

#### Week 18: Resume & LinkedIn
- [ ] **Mon-Wed (3 hrs):** Update resume with new skills and projects
- [ ] **Thu-Fri (2 hrs):** Optimize LinkedIn profile
- [ ] **Sat (2 hrs):** Write project descriptions and impact statements
- [ ] **Sun (1 hr):** Request recommendations/endorsements

#### Week 19: Interview Prep
- [ ] **Mon-Wed (3 hrs):** Practice SQL coding challenges (LeetCode, HackerRank)
- [ ] **Thu-Fri (2 hrs):** Practice Python data engineering questions
- [ ] **Sat (2 hrs):** Prepare behavioral interview answers (STAR method)
- [ ] **Sun (1 hr):** Research target companies

#### Week 20: Job Applications
- [ ] **Mon-Wed (3 hrs):** Apply to 10-15 data engineering positions
- [ ] **Thu-Fri (2 hrs):** Tailor resume for specific roles
- [ ] **Sat (2 hrs):** Network on LinkedIn, reach out to recruiters
- [ ] **Sun (1 hr):** Schedule mock interviews

**Phase 4 Deliverables:**
- [ ] 3 polished portfolio projects on GitHub
- [ ] Updated resume and LinkedIn
- [ ] Job applications submitted

---

## Progress Tracker

| Phase | Status | Completion Date |
|-------|--------|-----------------|
| Phase 1: Airflow | ⬜ Not Started | |
| Phase 2: dbt | ⬜ Not Started | |
| Phase 3: Cloud | ⬜ Not Started | |
| Phase 4: Portfolio | ⬜ Not Started | |

---

## Skills Checklist

### Technical Skills
- [ ] Apache Airflow (DAGs, Operators, Sensors, XComs)
- [ ] dbt (Models, Tests, Documentation, Macros)
- [ ] SQL (Advanced queries, window functions, CTEs)
- [ ] Python (Data processing, API calls, error handling)
- [ ] GCP (BigQuery, Cloud Storage, Cloud Composer)
- [ ] Git/GitHub (Version control, branching, PRs)
- [ ] Docker (Containerization basics)

### Soft Skills
- [ ] System design (Data architecture decisions)
- [ ] Documentation (Technical writing)
- [ ] Problem-solving (Debugging pipelines)
- [ ] Communication (Explaining technical concepts)

---

## Notes

_Use this space to track insights, challenges, and wins throughout your learning journey._

### Week 1 Notes:


### Key Learnings:


### Challenges Overcome:


### Ideas for Projects:

