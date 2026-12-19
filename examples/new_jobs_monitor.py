"""Only the jobs that appeared since the last run. Schedule it daily (cron, or an Apify schedule)."""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("recognizable_sieve/ats-jobs-by-company").call(run_input={
    "companies": ["stripe", "anthropic", "ramp", "notion", "palantir"],
    "titleKeywords": ["engineer"],
    "onlyNewSinceLastRun": True,
    "includeDescription": False,
    "maxJobs": 200,
})

jobs = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"{len(jobs)} new jobs")
for job in jobs:
    print(job["company"], "|", job["title"], "|", job["location"], "|", job["url"])
