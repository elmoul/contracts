---
slug: tsc-flags-for-strict-acceptance
title: "tsc in acceptance"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-23
provenance:
  runs: ["9a3eb72a-4fdf-48d8-8d99-d5c70dcce5de"]
  files: ["gen/ts/package.json"]
  decisions: ["D031"]
---
Install tsc; bundler resolution
In a scratch project npx resolves 'tsc' to an unrelated squatter package, so install typescript there and use its tsc. Inside gen/ts, npm ci installs it first, so npx tsc --noEmit is safe.
The installed tsc rejects --moduleResolution node10 (TS5108) and node16 with --module commonjs (TS5110). Passing: --module esnext --target es2022 --moduleResolution bundler, or --module node16 --moduleResolution node16.
