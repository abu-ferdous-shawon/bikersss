# Dev environment (facts, so nobody rediscovers them)

Codex: fill the blanks once from what you already know, verify each with one command, then keep this file current.

- Bench root: ______ (app folder is `apps/bikeparts`; bench root is two levels up)
- Site: bike_parts.skl
- Report PDFs use the standard Frappe renderer, wkhtmltopdf 0.12.6.1 with patched Qt. This bench user has a launcher in `~/.local/bin/wkhtmltopdf` and an isolated binary and JPEG library in `env/lib/shop-report-pdf/`. On another host, install a compatible patched wkhtmltopdf executable on the bench service PATH.
- App: bikeparts
- OS: WSL on Windows. Dev server: ______ (port, how it is started)
- Migrate: `cd <bench root> && bench --site bike_parts.skl migrate > /tmp/m.log 2>&1; tail -5 /tmp/m.log`
- Build: `bench build > /tmp/b.log 2>&1; tail -5 /tmp/b.log` (only if JS or CSS changed)
- Console: `bench --site bike_parts.skl console`
- Run one test module: ______ (exact command)
- Run all app tests: ______ (exact command)
- Test file naming: `bikeparts/test_*.py`
- Browser automation: **none available. Do not look for one.** UI is checked by hand by the owner.
- Backups before risky steps: ______ (command)
