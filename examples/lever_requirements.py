"""Requirements as lists from Lever postings, with the most common words across them."""
import os
import re
from collections import Counter

from apify_client import ApifyClient

STOP = set("a an and are as at be by for from in is of on or our that the to we with you your "
           "will have has this their they can may not other including such using ability".split())

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("recognizable_sieve/lever-jobs-scraper").call(run_input={
    "companies": ["palantir", "zoox"],
    "titleKeywords": ["engineer"],
    "includeDescription": False,
    "maxJobs": 100,
})

words = Counter()
count = 0
for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    if not job["requirements"]:
        continue
    count += 1
    print(f"\n{job['company']} | {job['title']}")
    for line in job["requirements"]:
        print("  -", line)
        words.update(w for w in re.findall(r"[a-z][a-z+#.]{2,}", line.lower()) if w not in STOP)

print(f"\nMost common words in the requirements of {count} jobs:")
for word, n in words.most_common(25):
    print(f"  {word:<16} {n}")
