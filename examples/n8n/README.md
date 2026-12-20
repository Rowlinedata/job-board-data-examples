# n8n workflow: new jobs to Slack

`new-jobs-to-slack.json` runs every morning, calls the [Company Jobs Scraper](https://apify.com/recognizable_sieve/ats-jobs-by-company) Actor through the Apify API, and posts each job that appeared since the last run to a Slack channel.

## Use it

1. In n8n: **Workflows → Import from File** and pick `new-jobs-to-slack.json`.
2. Open **Run Company Jobs Scraper** and add a *Header Auth* credential: name `Authorization`, value `Bearer <your Apify API token>`.
3. Edit the JSON body: put your companies in `companies` (names or careers-page URLs) and your title words in `titleKeywords`.
4. Connect Slack in **Post to Slack** and choose the channel.

`onlyNewSinceLastRun` keeps a memory per `monitorName`: the first run returns every matching job, later runs only the new ones. Each returned job is billed by Apify, so set `maxJobs` to a sensible cap.

The Slack node can be swapped for Google Sheets, email, Discord or anything else n8n supports.
