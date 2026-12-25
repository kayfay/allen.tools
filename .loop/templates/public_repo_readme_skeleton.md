# Public GitHub Repo Skeleton (`github.com/kayfay/<repo>`)

Use this 60-second inspection layout for every sanitized public repo (`agent-harness-core`, `cie-lab-vectorizer`, future synthetic PAL repo):

```text
<repo-name>/
├── README.md          # Your own 3-4 sentences ("why I built this") + quickstart + real benchmark/test table
├── DECISIONS.md       # 3-5 raw bullets: what broke first, dead-ends, why tool X beat Y
├── src/               # Clean standalone core (0 secrets, 0 NDA names, 0 upstream bloat)
├── tests/             # Runnable pytest / unittest suite
└── COLOPHON.md        # 2-line transparent note: human architecture vs. AI-assisted docs/tooling
```

## Quick Pre-Push Safety Check
- Zero `.env`, API keys, tokens, `credentials.json`, or `local.properties`
- Zero confidential client names or raw client dollar ledgers
- Zero huge media/APK/backup dumps (`> 5 MB`)
- Every claim in `README.md` matches a runnable command or test
