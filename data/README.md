# Sample data notes

## Columns

| Column | Meaning |
|---|---|
| company, title, department, team | as posted |
| location, city, region, country | main location |
| isRemote, workplaceType | remote flag and remote / hybrid / on-site |
| employmentType | FullTime, PartTime, Intern, Contract, Temporary |
| postedAt | when the job was published |
| salaryMin, salaryMax, salaryCurrency, salaryInterval | the headline range |
| compensationSummary | the range as the company displays it |
| hasEquity, hasBonus, hasCommission | compensation components present |
| compensationTierCount | number of pay tiers (more than 1 means pay differs by location or level) |
| secondaryLocationCount | number of additional locations |
| url | the posting |
| scrapedAt | collection time (UTC) |

## Read this before you use it

- These are **posted ranges**, not what people are paid.
- Only companies that publish pay are included, and they are mostly US companies covered by pay-transparency laws. This is not a sample of the whole market.
- When a job has several tiers, the headline range is a blend across them.
- Equity is a yes/no flag. Almost no company publishes an amount.
- The Plaid rows are partial (62 of 130 matching jobs).
- It is a snapshot of one day. Jobs close and ranges change.

## How it was collected

From the public Ashby job board API, with the [Ashby Jobs Scraper](https://apify.com/recognizable_sieve/ashby-jobs-scraper) on Apify, using the `withSalaryOnly` option. To get a fresh copy, or the same data for other companies, run it with your own list of company names. Job descriptions are left out of this file.
