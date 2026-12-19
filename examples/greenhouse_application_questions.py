"""The application form of each Greenhouse job: questions, required fields, cover letter."""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("recognizable_sieve/greenhouse-jobs-scraper").call(run_input={
    "companies": ["stripe"],
    "titleKeywords": ["engineer"],
    "includeApplicationQuestions": True,
    "includeDescription": False,
    "maxJobs": 20,
})

for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(f"\n{job['company']} | {job['title']}")
    print(f"  {job['applicationQuestionCount']} questions, "
          f"{job['customQuestionCount']} custom, "
          f"cover letter {'required' if job['coverLetterRequired'] else 'optional'}")
    for q in job["applicationQuestions"]:
        if q["isCustom"]:
            mark = "*" if q["required"] else " "
            print(f"  {mark} {q['label']}")
