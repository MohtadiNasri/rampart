# Privacy policy

_Last updated: 28 November 2026_

Rampart is a set of instructions (skills) for Claude. It has no server, no account, no analytics and no network calls of its own.

## What Rampart reads

The skills read only the files, logs and text **you point Claude at** (for example a pipeline file, a scanner report, an IAM export or an incident alert). These can contain personal data such as names, email addresses or IP addresses. Rampart does not look for personal data and does not read anything you didn't ask it to review.

## What Rampart stores

Each review is saved as a report on **your own machine**, in your project's `security-reports/` folder. Rampart adds that folder to `.gitignore` so reports are not committed. Reports can repeat details from the files you reviewed. You can delete them at any time.

## What Rampart sends

**Nothing.** Rampart sends no data to the author or to any third-party service. The author never receives your files, reports or usage data.

Your conversations with Claude are handled by Anthropic under its own terms and privacy policy. Rampart does not change that.

## Children

Rampart is a professional security tool and is not intended for users under 18.

## Contact

Questions or concerns: open an issue at https://github.com/MohtadiNasri/rampart/issues
