# Data Pipeline Learning Plan - Master Guide

## Purpose

This learning plan is designed to help you become **job-ready as a Data Engineer** with a focus on **pipeline automation**. By completing this program, you will:

1. Master **Apache Airflow** - the industry-standard orchestration tool
2. Learn **dbt** - the modern approach to data transformation
3. Gain **cloud skills** with GCP - essential for most data engineering roles
4. Build a **portfolio** that stands out with AI-enhanced projects
5. Be prepared for **interviews** and **job applications**

---

## Document Map

```
data-pipeline-learning-plan/
│
├── MASTER-GUIDE.md          ◄── YOU ARE HERE
│   Purpose: Central hub connecting all resources
│
├── README.md                ◄── MAIN LEARNING PLAN
│   Purpose: 20-week curriculum with weekly checklists
│   Contains: Course links, progress tracker, skills checklist
│   Use: Check off tasks as you complete them
│
├── setup/
│   │
│   ├── airflow-local-setup.md    ◄── START HERE (Week 1)
│   │   Purpose: Get Airflow running on your machine
│   │   Contains: Docker, pip, and Astro CLI setup options
│   │   Contains: Your first two DAGs (hello_world, api_pipeline)
│   │   Prerequisite for: Project 1
│   │
│   └── dbt-local-setup.md        ◄── Phase 2 Setup (Week 7)
│       Purpose: Get dbt running locally
│       Contains: DuckDB and PostgreSQL setup options
│       Contains: Sample models, tests, and documentation
│       Prerequisite for: Project 2
│
└── projects/
    │
    ├── project-1-api-pipeline/   ◄── Phase 1 Capstone (Week 6)
    │   Purpose: Apply Airflow skills to real ETL scenario
    │   Skills: API extraction, Python transforms, database loading
    │   Builds on: airflow-local-setup.md
    │
    ├── project-2-dbt-warehouse/  ◄── Phase 2 Capstone (Week 10)
    │   Purpose: Build dimensional data model with dbt
    │   Skills: Data modeling, SQL transforms, testing
    │   Builds on: dbt-local-setup.md, Project 1
    │
    └── project-3-claude-pipeline/ ◄── Phase 4 Differentiator (Week 16)
        Purpose: Create AI-enhanced pipeline (YOUR COMPETITIVE EDGE)
        Skills: Claude API, NLP, intelligent automation
        Builds on: Projects 1 & 2
```

---

## Learning Path Flow

```
                                    ┌─────────────────────────────┐
                                    │      MASTER-GUIDE.md        │
                                    │   (Start Here - Overview)   │
                                    └─────────────┬───────────────┘
                                                  │
                                                  ▼
                                    ┌─────────────────────────────┐
                                    │        README.md            │
                                    │  (20-Week Checklist Plan)   │
                                    └─────────────┬───────────────┘
                                                  │
                    ┌─────────────────────────────┼─────────────────────────────┐
                    │                             │                             │
                    ▼                             ▼                             ▼
        ┌───────────────────┐       ┌───────────────────┐       ┌───────────────────┐
        │  PHASE 1: AIRFLOW │       │   PHASE 2: DBT    │       │  PHASE 3: CLOUD   │
        │   (Weeks 1-6)     │       │   (Weeks 7-10)    │       │   (Weeks 11-15)   │
        └─────────┬─────────┘       └─────────┬─────────┘       └─────────┬─────────┘
                  │                           │                           │
                  ▼                           ▼                           │
        ┌───────────────────┐       ┌───────────────────┐                 │
        │ airflow-local-    │       │ dbt-local-        │                 │
        │ setup.md          │       │ setup.md          │                 │
        └─────────┬─────────┘       └─────────┬─────────┘                 │
                  │                           │                           │
                  ▼                           ▼                           │
        ┌───────────────────┐       ┌───────────────────┐                 │
        │ PROJECT 1:        │       │ PROJECT 2:        │                 │
        │ API Pipeline      │──────▶│ dbt Warehouse     │                 │
        └───────────────────┘       └─────────┬─────────┘                 │
                                              │                           │
                                              └─────────────┬─────────────┘
                                                            │
                                                            ▼
                                              ┌───────────────────────────┐
                                              │     PHASE 4: PORTFOLIO    │
                                              │      (Weeks 16-20)        │
                                              └─────────────┬─────────────┘
                                                            │
                                                            ▼
                                              ┌───────────────────────────┐
                                              │      PROJECT 3:           │
                                              │   Claude AI Pipeline      │
                                              │   (Your Differentiator)   │
                                              └─────────────┬─────────────┘
                                                            │
                                                            ▼
                                              ┌───────────────────────────┐
                                              │     JOB READY! 🎯         │
                                              └───────────────────────────┘
```

---

## Document Purposes & When to Use

### 1. MASTER-GUIDE.md (This Document)
**Purpose:** Orientation and navigation
**When to use:**
- First time opening this learning plan
- Feeling lost about what to do next
- Need to understand how pieces connect
- Looking for the big picture

---

### 2. README.md - Main Learning Plan
**Purpose:** Your day-to-day learning roadmap
**When to use:**
- Every study session - check off completed items
- Weekly planning - see what's coming up
- Track overall progress
- Find course links quickly

**Key Sections:**
| Section | Purpose |
|---------|---------|
| Course Links | Quick access to Coursera & Packt |
| Week-by-Week Checklist | Daily/weekly tasks to complete |
| Progress Tracker | Mark phases complete |
| Skills Checklist | Track skills acquired |
| Notes | Document your learning |

---

### 3. airflow-local-setup.md
**Purpose:** Get Airflow running on your machine
**When to use:**
- Week 1, Day 6 (Saturday of first week)
- Anytime you need to restart your Airflow environment
- Troubleshooting Airflow issues
- Reference for DAG syntax

**What You'll Build:**
- Local Airflow instance
- `hello_world` DAG - your first pipeline
- `api_pipeline` DAG - basic ETL pattern

**Prerequisites:** Docker Desktop installed

---

### 4. dbt-local-setup.md
**Purpose:** Get dbt running and understand data modeling
**When to use:**
- Week 7, Day 1 (Start of Phase 2)
- Setting up dbt for the first time
- Reference for dbt commands
- Learning data modeling patterns

**What You'll Build:**
- Local dbt project
- Staging models
- Mart models (dimensions & facts)
- Tests and documentation

**Prerequisites:** Phase 1 complete, Python installed

---

### 5. Project 1: API Pipeline
**Purpose:** Apply Airflow skills to a real-world scenario
**When to use:**
- Week 6 (Phase 1 Capstone)
- After completing Coursera Airflow modules
- Building your portfolio

**What You'll Build:**
- Full ETL pipeline
- API data extraction
- Data transformations
- Database loading

**Prerequisites:** airflow-local-setup.md complete

---

### 6. Project 2: dbt Warehouse
**Purpose:** Build a proper dimensional data model
**When to use:**
- Week 10 (Phase 2 Capstone)
- After completing dbt learning
- Building your portfolio

**What You'll Build:**
- Star schema data model
- Dimension tables
- Fact tables
- Full test coverage

**Prerequisites:** dbt-local-setup.md complete, Project 1 complete

---

### 7. Project 3: Claude AI Pipeline
**Purpose:** Create your competitive differentiator
**When to use:**
- Week 16 (Phase 4)
- After mastering Airflow + dbt
- Making your portfolio stand out

**What You'll Build:**
- AI-enhanced data pipeline
- Sentiment analysis automation
- Intelligent data enrichment

**Prerequisites:** Projects 1 & 2 complete, Claude API key

---

## Quick Reference: What to Do When

| Situation | Go To |
|-----------|-------|
| "I'm just starting" | This guide → README.md → airflow-local-setup.md |
| "What should I study today?" | README.md (Week-by-Week Checklist) |
| "Airflow won't start" | airflow-local-setup.md (Troubleshooting) |
| "How do I write a DAG?" | airflow-local-setup.md (Sample DAGs) |
| "Starting dbt" | dbt-local-setup.md |
| "dbt commands reference" | dbt-local-setup.md (Essential Commands) |
| "Ready for a project" | projects/ folder (matching your phase) |
| "What's the job market value?" | README.md (intro) + Project 3 README |
| "Lost and confused" | This guide (Document Map) |

---

## Course Resources Quick Links

### Coursera
| Course | Phase | Link |
|--------|-------|------|
| IBM ETL & Airflow | 1 | [coursera.org/learn/etl-and-data-pipelines-shell-airflow-kafka](https://www.coursera.org/learn/etl-and-data-pipelines-shell-airflow-kafka) |
| Data Modeling (dbt) | 2 | [coursera.org/learn/data-modeling-transformation-serving](https://www.coursera.org/learn/data-modeling-transformation-serving) |
| GCP Data Engineer | 3 | [coursera.org/professional-certificates/gcp-data-engineering](https://www.coursera.org/professional-certificates/gcp-data-engineering) |

### Packt
| Book | Phase | Link |
|------|-------|------|
| Apache Airflow Best Practices | 1 | [packtpub.com](https://www.packtpub.com/en-us/product/apache-airflow-best-practices-9781805129332) |
| Data Engineering with dbt | 2 | [packtpub.com](https://www.packtpub.com/en-us/product/data-engineering-with-dbt-9781803246284) |

### Free Resources
| Resource | Purpose | Link |
|----------|---------|------|
| Airflow Docs | Reference | [airflow.apache.org/docs](https://airflow.apache.org/docs/) |
| dbt Learn | Free courses | [courses.getdbt.com](https://courses.getdbt.com/) |
| Claude API Docs | AI integration | [docs.anthropic.com](https://docs.anthropic.com/) |

---

## Success Metrics

### Phase 1 Complete When:
- [ ] Airflow running locally
- [ ] Coursera ETL course certificate earned
- [ ] Project 1 on GitHub with README
- [ ] Can explain DAGs, Operators, and scheduling

### Phase 2 Complete When:
- [ ] dbt project with passing tests
- [ ] Understand staging → mart pattern
- [ ] Project 2 on GitHub with README
- [ ] Can explain dimensional modeling

### Phase 3 Complete When:
- [ ] Coursera GCP certificate earned
- [ ] Deployed pipeline to cloud
- [ ] Understand BigQuery, GCS, Cloud Composer

### Phase 4 Complete When:
- [ ] 3 portfolio projects on GitHub
- [ ] Resume updated with new skills
- [ ] LinkedIn profile optimized
- [ ] Applied to 10+ jobs

---

## Motivation & Reminders

### Why This Path Works:
1. **Airflow first** - Required skill for 70%+ of data engineering jobs
2. **dbt second** - Fastest-growing tool in the modern data stack
3. **Cloud third** - Validates enterprise-readiness
4. **AI project** - Makes you memorable to hiring managers

### When You Feel Stuck:
- It's normal! Data engineering has a learning curve
- Focus on ONE concept at a time
- Build something small, then expand
- Ask for help in communities (dbt Slack, Airflow Slack, Reddit)

### Remember:
> "The best time to start was yesterday. The second best time is now."

---

## Getting Started Checklist

Do these TODAY to build momentum:

- [ ] Read this entire MASTER-GUIDE.md
- [ ] Open README.md and bookmark it
- [ ] Install Docker Desktop if not installed
- [ ] Sign up for Coursera (free trial or subscription)
- [ ] Access Packt subscription
- [ ] Set a daily study time in your calendar
- [ ] Join communities:
  - [Apache Airflow Slack](https://apache-airflow-slack.herokuapp.com/)
  - [dbt Community Slack](https://www.getdbt.com/community/)
  - [r/dataengineering](https://www.reddit.com/r/dataengineering/)

---

## Questions?

If something in these documents is unclear:
1. Check the relevant setup guide's troubleshooting section
2. Search the official documentation
3. Ask in the community Slack channels
4. Re-read this guide for navigation help

---

**Good luck on your data engineering journey! 🚀**

*Last updated: January 2026*
