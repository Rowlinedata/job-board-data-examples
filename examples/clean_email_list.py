"""Reads emails.txt (one address per line), writes good.txt and prints suggested typo fixes."""
import os

from apify_client import ApifyClient

with open("emails.txt", encoding="utf-8") as f:
    emails = [line.strip() for line in f if line.strip()]

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("recognizable_sieve/bulk-email-checker").call(run_input={"emails": emails})
rows = list(client.dataset(run["defaultDatasetId"]).iterate_items())

good = [r["email"] for r in rows if r["status"] == "ok" and not r["isRoleAccount"]]
with open("good.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(good) + "\n")

print(f"{len(emails)} in, {len(good)} worth sending to (good.txt)\n")
for r in rows:
    if r["didYouMean"]:
        print(f"typo:   {r['email']}  ->  {r['didYouMean']}")
    elif r["status"] != "ok":
        print(f"{r['status']:<7} {r['email']}  ({r['reason']})")
