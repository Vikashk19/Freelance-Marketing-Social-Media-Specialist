# Freelance Marketing & Social Media Specialist

Portfolio documentation and reproducible campaign-reporting workflow demonstrating social media planning, QA review, event promotion, and engagement analytics for a café client.

> **Data Transparency Note:** `cafe_campaign_sample_data.csv` and `content_calendar_sample.csv` contain **synthetic sample demonstration data** created to illustrate the tracking schema and Python reporting workflow (no confidential client metrics are exposed).

## Repository Contents
- `cafe_campaign_sample_data.csv` — 90-day synthetic social & event campaign dataset.
- `content_calendar_sample.csv` — 20-entry sample content production & QA calendar.
- `analyze_campaigns.py` — Python script calculating reach, engagement rate, format performance, and event RSVPs.
- `Campaign_Findings_Sample.md` — Computed report generated from the sample CSV.
- `campaign_platform_chart.svg` — Summary chart rendered from the sample dataset.

## Visual Overview
![Average Engagement Rate by Format (Sample Data)](campaign_platform_chart.svg)

## Run Locally
```bash
pip install pandas
python analyze_campaigns.py
```
