# Project 3: AI-Enhanced Data Pipeline with Claude

## Overview
Build a data pipeline that integrates Claude AI for intelligent data processing, enrichment, and analysis - your unique differentiator for job applications!

## Skills Practiced
- Anthropic Claude API integration
- AI-powered data enrichment
- Prompt engineering for data tasks
- Airflow + Claude orchestration
- Cost-effective AI batch processing

## Use Cases

### Option A: Sentiment Analysis Pipeline
Analyze customer reviews/feedback using Claude.

### Option B: Data Classification Pipeline
Automatically categorize unstructured data.

### Option C: Data Quality Pipeline
Use Claude to identify and fix data quality issues.

### Option D: Text Summarization Pipeline
Summarize long documents or articles.

## Project: Customer Feedback Analysis

### Architecture

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   Extract    │────▶│   Analyze    │────▶│    Store     │
│ (CSV/API)    │     │  (Claude)    │     │  (Database)  │
└──────────────┘     └──────────────┘     └──────────────┘
                            │
                            ▼
                     ┌──────────────┐
                     │   Enrich     │
                     │ - Sentiment  │
                     │ - Category   │
                     │ - Summary    │
                     └──────────────┘
```

## Setup Instructions

### 1. Get Claude API Key

```bash
# Sign up at console.anthropic.com
# Create API key
# Set environment variable
export ANTHROPIC_API_KEY="your-key-here"
```

### 2. Install Dependencies

```bash
pip install anthropic pandas
```

### 3. Basic Claude Integration

```python
import anthropic

client = anthropic.Anthropic()

def analyze_feedback(feedback_text: str) -> dict:
    """Analyze customer feedback using Claude"""

    prompt = f"""Analyze this customer feedback and return a JSON object with:
    - sentiment: "positive", "negative", or "neutral"
    - category: main topic (e.g., "shipping", "product_quality", "customer_service")
    - summary: one-sentence summary
    - action_needed: boolean if follow-up is required
    - priority: "high", "medium", or "low"

    Feedback: {feedback_text}

    Return only valid JSON, no other text."""

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=500,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return json.loads(message.content[0].text)
```

## DAG Structure

```
feedback_analysis_pipeline
├── extract_feedback
│   └── Load CSV or fetch from API
├── batch_for_analysis
│   └── Group feedback into batches
├── analyze_with_claude
│   └── Send batches to Claude API
├── parse_results
│   └── Extract structured data from responses
├── transform_results
│   └── Clean and validate AI outputs
├── load_to_database
│   └── Store enriched data
└── generate_report
    └── Create summary dashboard data
```

## Sample DAG Code

```python
"""
Customer Feedback Analysis Pipeline with Claude
"""
from datetime import datetime, timedelta
import json
import anthropic
from airflow import DAG
from airflow.operators.python import PythonOperator


default_args = {
    'owner': 'airflow',
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}


def extract_feedback(**context):
    """Load feedback data"""
    # Sample data - in real scenario, fetch from database/API
    feedback_data = [
        {"id": 1, "text": "Great product! Arrived quickly and works perfectly.", "date": "2024-01-15"},
        {"id": 2, "text": "Terrible experience. Package was damaged and customer service was unhelpful.", "date": "2024-01-16"},
        {"id": 3, "text": "Product is okay but shipping took too long.", "date": "2024-01-17"},
        {"id": 4, "text": "Love it! Will definitely buy again.", "date": "2024-01-18"},
        {"id": 5, "text": "The instructions were confusing but the product itself is good.", "date": "2024-01-19"},
    ]
    context['ti'].xcom_push(key='feedback', value=feedback_data)
    return len(feedback_data)


def analyze_with_claude(**context):
    """Analyze feedback using Claude API"""
    ti = context['ti']
    feedback_data = ti.xcom_pull(key='feedback', task_ids='extract_feedback')

    client = anthropic.Anthropic()
    results = []

    for item in feedback_data:
        prompt = f"""Analyze this customer feedback and return a JSON object with:
        - sentiment: "positive", "negative", or "neutral"
        - category: main topic (shipping, product_quality, customer_service, documentation, general)
        - summary: one-sentence summary (max 15 words)
        - action_needed: true/false if follow-up required
        - priority: "high", "medium", or "low"

        Feedback: {item['text']}

        Return only valid JSON."""

        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=300,
            messages=[{"role": "user", "content": prompt}]
        )

        try:
            analysis = json.loads(message.content[0].text)
            analysis['feedback_id'] = item['id']
            analysis['original_text'] = item['text']
            analysis['date'] = item['date']
            results.append(analysis)
        except json.JSONDecodeError:
            print(f"Failed to parse response for feedback {item['id']}")
            results.append({
                'feedback_id': item['id'],
                'error': 'Failed to parse',
                'raw_response': message.content[0].text
            })

    ti.xcom_push(key='analyzed', value=results)
    return len(results)


def generate_summary(**context):
    """Generate summary statistics"""
    ti = context['ti']
    analyzed = ti.xcom_pull(key='analyzed', task_ids='analyze_with_claude')

    summary = {
        'total': len(analyzed),
        'sentiment_breakdown': {},
        'category_breakdown': {},
        'action_needed_count': 0,
        'high_priority_count': 0
    }

    for item in analyzed:
        if 'error' not in item:
            # Count sentiments
            sent = item.get('sentiment', 'unknown')
            summary['sentiment_breakdown'][sent] = summary['sentiment_breakdown'].get(sent, 0) + 1

            # Count categories
            cat = item.get('category', 'unknown')
            summary['category_breakdown'][cat] = summary['category_breakdown'].get(cat, 0) + 1

            # Count action needed
            if item.get('action_needed'):
                summary['action_needed_count'] += 1

            # Count high priority
            if item.get('priority') == 'high':
                summary['high_priority_count'] += 1

    print("=" * 50)
    print("FEEDBACK ANALYSIS SUMMARY")
    print("=" * 50)
    print(f"Total analyzed: {summary['total']}")
    print(f"\nSentiment breakdown:")
    for k, v in summary['sentiment_breakdown'].items():
        print(f"  {k}: {v}")
    print(f"\nCategory breakdown:")
    for k, v in summary['category_breakdown'].items():
        print(f"  {k}: {v}")
    print(f"\nAction needed: {summary['action_needed_count']}")
    print(f"High priority: {summary['high_priority_count']}")
    print("=" * 50)

    return summary


with DAG(
    dag_id='feedback_analysis_claude',
    default_args=default_args,
    description='Analyze customer feedback with Claude AI',
    schedule_interval='@daily',
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['ai', 'claude', 'nlp'],
) as dag:

    extract = PythonOperator(
        task_id='extract_feedback',
        python_callable=extract_feedback,
    )

    analyze = PythonOperator(
        task_id='analyze_with_claude',
        python_callable=analyze_with_claude,
    )

    summarize = PythonOperator(
        task_id='generate_summary',
        python_callable=generate_summary,
    )

    extract >> analyze >> summarize
```

## Cost Optimization Tips

1. **Batch requests** - Group multiple items in one API call
2. **Use appropriate model** - Claude Haiku for simple tasks, Sonnet for complex
3. **Cache results** - Don't re-analyze unchanged data
4. **Set max_tokens wisely** - Don't over-allocate tokens
5. **Use structured outputs** - Request JSON for easier parsing

## Milestones

- [ ] Claude API key configured
- [ ] Basic API call working
- [ ] DAG extracts sample data
- [ ] Claude analysis integrated
- [ ] Results stored properly
- [ ] Summary report generated
- [ ] Error handling implemented
- [ ] Documentation complete

## Stretch Goals

- [ ] Add batch processing for large datasets
- [ ] Implement caching layer
- [ ] Create dashboard visualization
- [ ] Add anomaly detection
- [ ] Multi-language support
- [ ] Cost tracking and alerts

## Portfolio Value

This project demonstrates:
- **AI/ML Integration** - Hot skill in 2024/2025
- **API Integration** - Working with external services
- **Data Engineering** - Full pipeline implementation
- **Problem Solving** - Real business use case
- **Modern Stack** - Cutting-edge technology

### Resume Bullet Points

- "Built AI-enhanced data pipeline using Claude API and Apache Airflow, automating customer feedback analysis with 95% accuracy"
- "Reduced manual review time by 80% through automated sentiment analysis and categorization pipeline"
- "Implemented cost-optimized batch processing for AI API calls, reducing costs by 60%"
