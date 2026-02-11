# Security Policy

## Secrets handling

Never commit:

- API keys (`OPENROUTER_API_KEY`, `FAL_KEY`, `FINANCIAL_DATASETS_API_KEY`)
- Brokerage credentials (`APCA_API_KEY_ID`, `APCA_API_SECRET_KEY`)
- Bot tokens / chat IDs
- Runtime files (`openclaw.json`, `.env`, journal/traces)

Use local env files outside the repository and system secret stores when possible.

## Safe publication checklist

1. Run secret scan before push.
2. Confirm `git status` has no runtime logs/journals/traces.
3. Publish only templates and reusable code.
4. Keep legal review for knowledge corpus and copyrighted text.
