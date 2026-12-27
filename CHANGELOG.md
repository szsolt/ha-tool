# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- `todo` shows, adds, ticks off and removes items on a to-do list, such as the
  shopping list.

## [0.5.0] - 2026-12-24

### Added

- `on` shows what is on now and since when, ignoring Home Assistant restarts.

- `history --no-restarts` hides short dropouts, such as a Home Assistant
  restart, so they don't look like the device switching off and on.

### Changed

- `history` and `logbook` show local time with its offset instead of UTC.

- `--since` and `--until` read a time without a zone as local time.

## [0.4.3] - 2026-10-27

### Changed

- Added `llms.txt` so AI search tools can find the docs. README headings now
  name the task they solve.

- README shows a terminal screenshot.

## [0.4.2] - 2026-10-27

### Fixed

- `remove-config-entry` always failed with "Unknown command": HA has no
  WebSocket command for it. It now deletes the entry over REST.

- Connection-failure message told users to check `HASS_URL`, but `HASS_SERVER`
  is the primary variable (`HASS_URL` is only a fallback). Anyone who had set
  `HASS_SERVER` was pointed at the wrong thing.

### Changed

- The skill file now has `name`/`description` frontmatter, so it installs as a
  standard `SKILL.md` in Claude Code, Cursor and other agents.

- The skill tells agents to run `uvx ha-tool` when `ha-tool` is not installed.

- README's "For AI Agents" section now documents the agent-facing contract
  explicitly: JSON on every command, stdout kept clean, meaningful exit codes,
  and which commands read vs. write.

## [0.4.1] - 2026-08-11

### Fixed

- README documented `verify -m` for missing-only output; the flag is `--filter missing` (`-m` was removed when `--missing-only` became `--filter`). The example errored out as written.
- Documentation still described the CLI as Click-based after the migration to Typer. The "adding a new command" recipe in `CLAUDE.md` was actively wrong — it referenced `@cli.command()` and `ctx.obj["output"]`, neither of which exists any more.
- README install instructions now lead with `uv tool install ha-tool` and no longer say the package is unpublished.
- `bulk.py` and `timeparse.py` were missing from the module listings in `CLAUDE.md` and `CONTRIBUTING.md`.

### Added

- `check-docs.sh` now parse-checks every `ha-tool` example in the docs against the real CLI, and CI runs it. This is what caught the `verify -m` error; stale examples previously went unnoticed until a user hit them.

## [0.4.0] - 2026-08-11

### Added

- `set-entity`: edit entity registry fields (name, entity_id, area, labels, icon, device_class, disabled/hidden, entity_category) live via config/entity_registry/update.
- `bulk-rename`: regex-based bulk entity_id rename with dry-run preview, collision/cross-domain detection, and an all-or-nothing --apply gate.
- `stale-report`: sweep for unhealthy entities (unavailable/unknown/stale/restored/orphaned/disabled/hidden) with domain/area/integration/flag filters.
- `device-inspect`: device-centric view (metadata + full entity roster) resolved by device_id or name substring.
- `wrap-entity`: create a switch_as_x wrapped entity (switch -> light/fan/cover/lock/siren/valve) with an optional name.
- `rename-entity` — Change an entity's `entity_id` in the entity registry (via `config/entity_registry/update` with `new_entity_id`). Works for integration-provided entities since the override is keyed by unique_id; handy after an integration rebuild re-assigns entity_ids and existing templates/config still point at the old ones.
- Test suite (pytest) — the repo previously had none. CI now runs it on 3.12 and 3.13.
- Shell completion (`--install-completion` / `--show-completion`) and rich `--help` rendering.
- Pre-commit hook (`scripts/check-docs.sh`) gating command documentation, ruff, and mypy.

### Changed

- CLI migrated from Click to Typer. The command surface is unchanged.

## [0.3.0] - 2026-06-17

### Added

- `lovelace-refresh` — Reload YAML-mode Lovelace dashboards from disk into Home Assistant's in-memory cache (via `lovelace/config` with `force=true`). With no arguments, discovers all yaml-mode dashboards and refreshes them plus the built-in default; accepts explicit URL paths. Exits 1 if any refresh fails.

### Changed

- WebSocket client now uses a 10s connect `open_timeout` so a hung Home Assistant doesn't block indefinitely.
- Restructured documentation: CLI usage docs now live solely in the installable skill (`skills/ha-tool.md`); `AGENTS.md` is now a signpost for working on the repo.

## [0.2.0] - 2026-05-01

### Added

- **Discovery**
  - `info` — Core config (version, location, units, components)
  - `panels` — Registered UI panels
  - `config-entries` — Integration config entries (with `--domain` filter)
  - `labels` — Label registry
  - `floors` — Floor registry
  - `categories` — Category registry by scope

- **History & Logs**
  - `history` — State history of an entity over a time window
  - `logbook` — Human-readable activity log
  - `error-log` — Fetch Home Assistant's error log

- **Diagnostics**
  - `health` — System health snapshot per integration
  - `repairs` — Active repair issues
  - `notifications` — List and dismiss persistent notifications

- **Live & Calendar**
  - `watch` — Stream Home Assistant events as NDJSON
  - `calendars` — List calendar entities
  - `calendar` — Events for a calendar entity over a time window

- **Registry Cleanup** (destructive, with `--yes` confirmation)
  - `remove-entity` — Remove a helper/manual entity
  - `remove-device` — Disassociate a device from a config entry
  - `remove-config-entry` — Remove an integration config entry and its entities

- **Configuration**
  - `check-config` — Validate `configuration.yaml` via REST `/api/config/core/check_config`

- `--version` flag, time/duration parsing helpers, and REST helpers.

## [0.1.0] - 2026-04-03

### Added

- **Entity Discovery**
  - `search` — Find entities by name, domain, device class, area, or integration
  - `inspect` — Get full details for one or more entities
  - `get` — Get current state of a single entity
  - `areas` — List all configured areas
  - `domains` — List all entity domains with counts
  - `integrations` — List all integrations with entity counts
  - `services` — List or search available service actions
  - `verify` — Validate entity references in YAML/config files

- **Control Commands**
  - `call` — Call any Home Assistant service with JSON data/targets
  - `reload` — Reload automations, scripts, scenes, and other configuration
  - `restart` — Restart Home Assistant (with confirmation)
  - `template` — Render Jinja2 templates

- **Output Formats**
  - Human-readable table output (default)
  - JSON output (`-o json`) for scripting and AI agents

- **Search Features**
  - Substring matching (default)
  - Glob patterns (`*`, `?`)
  - Regex patterns (auto-detected)
  - Filters: `--domain`, `--device-class`, `--area`, `--integration`

- **Documentation**
  - `AGENTS.md` — Structured documentation for AI agent consumption
