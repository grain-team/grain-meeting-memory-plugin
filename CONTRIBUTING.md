# Contributing

## Dogfooding

Use it on real work, not demos. When something is great or wrong, capture: your prompt, whether the right skill fired, whether it found the right meetings, whether you trusted the output without re-checking, and whether an artifact was sendable as-is. Then open a PR or an issue. Repeated failures matter more than one-offs.

Test prompts per skill: [docs/test-prompts.md](docs/test-prompts.md).
Design, decision log, and dogfood protocol: [DESIGN.md](DESIGN.md).
Editing skill descriptions? Run the routing regression first: `python3 evals/run-triggers.py`.

## Building the ChatGPT package

ChatGPT takes uploaded ZIPs rather than syncing from this repo. Build them with:

```
python3 scripts/build-chatgpt-zips.py
```

This writes to `dist/chatgpt/` (gitignored):

- `<name>-<version>.zip` — the plugin package, named after `name` in `plugin.json`. Upload it at [platform.openai.com/plugins](https://platform.openai.com/plugins) through **With MCP**, both for the first submission and for every later change to skills or listing metadata.
- `skills/<skill>.zip` — one standalone skill each, for trying a skill in ChatGPT via Skills → Add → Upload from your computer. These carry no MCP config, so the Grain app must already be connected.

The package is described by `plugin.json` (identity and the ChatGPT listing, under `extensions.com.openai.interface`) and `mcp.json` (the Grain server). Authentication is configured on the app in the portal; an upload that declares auth in `mcp.json` is rejected. The ChatGPT package is versioned on its own, separately from the Claude and Cursor manifests. Bump `version` in `plugin.json` for every upload; the portal rejects an update that reuses a published version. `name` is the id the portal assigned to the published plugin, and an upload under any other name is rejected. The listing fields mirror what is live, so change them only when you mean to change the listing.

Each skill's ChatGPT listing (display name, short description, default prompt) lives in `skills/<skill>/agents/openai.yaml`. Other clients ignore that file.

Skills are edited once, in `skills/` and `references/`. The build copies the playbooks each skill cites into that skill's own `references/` and rewrites the "plugin's root directory" sentence in its `SKILL.md` to match, so keep that sentence's wording intact.
