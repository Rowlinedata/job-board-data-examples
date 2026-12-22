# Job board data examples

Short, runnable examples for pulling structured job data (salary, equity, application questions, requirements) from the public job boards of Greenhouse, Lever and Ashby, plus a DNS-only email list check.

Each script calls an [Apify](https://apify.com) Actor and prints or saves the result. You need a free Apify account and its API token.

```bash
pip install apify-client
export APIFY_TOKEN=<your token>
python examples/ashby_salary_benchmark.py
```

## Examples

| Script | What it does | Actor |
|---|---|---|
| [`ashby_salary_benchmark.py`](examples/ashby_salary_benchmark.py) | Salary ranges and equity flags for a list of startups, saved as CSV with a median per company | [Ashby Jobs Scraper](https://apify.com/recognizable_sieve/ashby-jobs-scraper) |
| [`greenhouse_application_questions.py`](examples/greenhouse_application_questions.py) | The application form of each job: questions, required fields, cover letter yes/no | [Greenhouse Jobs Scraper](https://apify.com/recognizable_sieve/greenhouse-jobs-scraper) |
| [`lever_requirements.py`](examples/lever_requirements.py) | Requirements and responsibilities as lists, with a count of the most common words | [Lever Jobs Scraper](https://apify.com/recognizable_sieve/lever-jobs-scraper) |
| [`new_jobs_monitor.py`](examples/new_jobs_monitor.py) | Only the jobs that appeared since the last run, across companies on any of 11 platforms | [Company Jobs Scraper](https://apify.com/recognizable_sieve/ats-jobs-by-company) |
| [`clean_email_list.py`](examples/clean_email_list.py) | Reads a text file of emails, writes the ones worth sending to and the suggested typo fixes | [Bulk Email Checker](https://apify.com/recognizable_sieve/bulk-email-checker) |

No code: [`examples/n8n/`](examples/n8n/) has an n8n workflow that posts new jobs from the companies you list to a Slack channel every morning.

## Sample data

[`data/ashby_startup_salaries_2026-12.csv`](data/ashby_startup_salaries_2026-12.csv): 2,406 open jobs with a published salary range from 23 companies (OpenAI, Ramp, Perplexity, Harvey and others), collected on 16 December 2026. Posted ranges, not actual pay; see the notes in [`data/README.md`](data/README.md).

## Cost

The job Actors charge $1.50 per 1,000 jobs returned, the email checker $0.50 per 1,000 emails. Filters run before charging, and Apify's free plan includes monthly credit, so every example here runs for a few cents or less.

## Notes

- All data comes from public job board APIs that the platforms provide for this purpose. No login, no HTML scraping.
- Salary and equity appear only where the company publishes them.
- Company names are the slug in the careers URL, for example `jobs.ashbyhq.com/ramp` → `ramp`. The combined Actor works out the platform by itself.

MIT licence.
