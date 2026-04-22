# Deployment

## Files
- `deploy/Caddyfile`
- `deploy/meta-ads-manager-api.service`
- `deploy/meta-ads-manager-worker.service`

## Steps
1. Copy `.env.example` to `.env` and fill secrets.
2. Install dependencies: `npm install`.
3. Build/start API: `npm run start --workspace=00-foundation`
4. Start worker: `npm run worker --workspace=00-foundation`
5. Install systemd units and enable them.
6. Put Caddy in front of port 3000.

## Notes
- Do not store raw secrets in repo docs.
- Meta Ads and KIE providers remain stop-and-ask-owner when auth fails.
