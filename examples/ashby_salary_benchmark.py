"""Salary ranges and equity flags for a list of startups on Ashby, saved as CSV."""
import csv
import os
import statistics
from collections import defaultdict

from apify_client import ApifyClient

COMPANIES = ["openai", "ramp", "perplexity", "cohere", "linear"]

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("recognizable_sieve/ashby-jobs-scraper").call(run_input={
    "companies": COMPANIES,
    "titleKeywords": ["engineer"],
    "withSalaryOnly": True,
    "includeDescription": False,
    "maxJobs": 500,
})
jobs = list(client.dataset(run["defaultDatasetId"]).iterate_items())

fields = ["company", "title", "location", "salaryMin", "salaryMax", "salaryCurrency",
          "salaryInterval", "hasEquity", "hasBonus", "url"]
with open("ashby_salaries.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(jobs)

by_company = defaultdict(list)
for job in jobs:
    if job["salaryCurrency"] == "USD" and job["salaryInterval"] == "year":
        by_company[job["company"]].append((job["salaryMin"], job["salaryMax"]))

print(f"{len(jobs)} jobs saved to ashby_salaries.csv\n")
for company, ranges in sorted(by_company.items()):
    low = statistics.median(r[0] for r in ranges)
    high = statistics.median(r[1] for r in ranges)
    print(f"{company:<14} {len(ranges):>4} jobs   median range ${low:,.0f} - ${high:,.0f}")
