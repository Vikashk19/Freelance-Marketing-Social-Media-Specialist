"""Reproducible engagement analysis on cafe_campaign_sample_data.csv (SYNTHETIC DEMO DATA)."""
import pandas as pd

df = pd.read_csv("cafe_campaign_sample_data.csv")
print(f"Posts analysed (sample): {len(df)} | Total Reach: {df['reach'].sum():,} | Total Engagements: {df['total_engagements'].sum():,}")
print(f"Overall Avg Engagement Rate: {df['engagement_rate_pct'].mean():.2f}%")
print("\nBy Format:")
print(df.groupby("platform_format").agg(posts=("date","count"), total_reach=("reach","sum"), avg_er=("engagement_rate_pct","mean"), rsvps=("event_rsvps","sum")).round(2).sort_values("avg_er", ascending=False))
print("\nBy Campaign:")
print(df.groupby("campaign").agg(posts=("date","count"), avg_reach=("reach","mean"), avg_er=("engagement_rate_pct","mean"), rsvps=("event_rsvps","sum")).round(2).sort_values("avg_er", ascending=False))
