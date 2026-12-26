# Client setup and support boundaries

The profile location/protocol belongs to this package; no client automatically loads an arbitrary `profile.json`. The skill instructs the agent to read it on each invocation. File and MCP access still require the client's normal permissions. Do not rewrite global instructions or authentication settings merely to install this skill.

## Common installation

Copy the runtime files (`SKILL.md`, `references/`, `resources/`) together into a folder named `genshin-archive-companion` at the chosen client skill location. Development tests, README and licenses can remain in the source checkout; keep license/NOTICE when redistributing. Do not install a second stale copy with the same name at another precedence level.

Set up Genshin Archive MCP using the client's supported connection mechanism. Do not bundle a private endpoint/token in the skill. Invoke the skill explicitly during acceptance testing and confirm it is loaded; implicit discovery is not proof that it executed.

## Documented skill locations

| Client | Personal/global location | Workspace location |
| --- | --- | --- |
| Codex | `~/.agents/skills/genshin-archive-companion/` | `.agents/skills/genshin-archive-companion/` within the relevant project scope |
| Claude Code | `~/.claude/skills/genshin-archive-companion/` | `.claude/skills/genshin-archive-companion/` |
| Hermes | `$HERMES_HOME/skills/genshin-archive-companion/` in the active profile; `~/.hermes/skills/genshin-archive-companion/` for the default profile | Use the active profile location; do not assume another client's workspace directory is scanned |
| Antigravity App / CLI | `~/.gemini/config/skills/genshin-archive-companion/` (also documented shared `~/.agents/skills/` with precedence caveats) | `.agents/skills/genshin-archive-companion/` |
| Antigravity standalone IDE | `~/.gemini/config/skills/genshin-archive-companion/` | `.agents/skills/genshin-archive-companion/` |

`~` means the actual execution user's home. Check current client documentation and installed version before choosing a path; cloud/mobile and remote sessions may use a different filesystem. Do not claim cross-device persistence from a desktop-only installation.

Explicit invocation: Codex can use `$genshin-archive-companion`; Claude Code and Antigravity support `/genshin-archive-companion` in their documented skill interfaces. A natural-language request naming the skill can also be used when the host supports it. Tool definitions/reloads follow the host's behavior, not this package's assumptions.

For Hermes, use its supported Skills Hub installation flow for the GitHub package. Select the intended profile first, keep the normal security scan, and verify that the installed package includes `references/` and `resources/`. A named profile uses its own Hermes home; installing into the default profile does not establish installation in every profile. Confirm discovery by loading the installed skill. This public package has not been acceptance-tested in Hermes; a separately customized personal skill is not the same installation.

## Hermes skill lock

Hermes can revise installed skills through background self-improvement and curator work. Those edits may introduce local assumptions or drift from the published instructions. Lock this skill if you prefer to keep its installed content unchanged by the agent.

Run `hermes curator lock genshin-archive-companion` in the intended profile. For a named profile, use `hermes -p PROFILE curator lock genshin-archive-companion`, replacing `PROFILE` with its name. Check the result with `hermes -p PROFILE curator status` (omit `-p PROFILE` for the default profile).

The lock also blocks ordinary agent edits to the skill; it does not stop the skill from reading MCP data or using the separate private preference profile. It is optional and this package does not enable it automatically. A curator pin prevents archival; it is not an edit lock.

Before an intentional content update, unlock it yourself with `hermes -p PROFILE curator unlock genshin-archive-companion`, update and review the package, then lock it again. The agent cannot lift the lock. Keep the private preference profile outside the skill directory throughout the update.

## Optional persistent routing

A normal skill invocation can read the profile without any global rule changes. If the user wants reliable routing for Genshin questions, offer a short, Genshin-scoped pointer in an existing persistent instruction file:

- Codex: user `AGENTS.md` under its actual Codex home, or project `AGENTS.md`; check for `AGENTS.override.md` precedence.
- Claude Code: `~/.claude/CLAUDE.md` or project `CLAUDE.md`.
- Antigravity: `~/.gemini/GEMINI.md` or project `GEMINI.md`/`AGENTS.md`, per its documented discovery rules.

Suggested content:

> For Genshin account advice, load the installed genshin-archive-companion skill. Follow its private-profile loading protocol before personalizing advice. Do not assume preferences from prior conversation history.

Ask permission before adding this pointer. Merge into the existing file without replacing unrelated instructions. Do not create automatic imports to an unapproved private file or make the whole skill always active for unrelated work.

## Support status

| Capability | Codex | Claude Code | Antigravity | Hermes |
| --- | --- | --- | --- | --- |
| Skill file structure and discovery | Documented | Documented | Documented | Documented |
| Persistent instruction routing | Documented | Documented | Documented | Not covered here; use normal skill discovery |
| Shared private profile protocol | Defined by this package | Defined by this package | Defined by this package | Defined by this package |
| Fresh-session profile behavior in an actual client | User-reported pass; version not recorded | User acceptance pending | User acceptance pending | User acceptance pending |
| MCP + calculation + profile end-to-end workflow | User-reported limited pass; full checklist pending | User acceptance pending | User acceptance pending | User acceptance pending |

Do not relabel documented compatibility as runtime-tested support. Record the actual client/version and outcomes when running [manual acceptance](../tests/manual-clients.md). Passing packaging/schema tests alone is insufficient.

## Official documentation

- [Hermes skills and installation](https://hermesagent.com/docs/user-guide/features/skills)

- [Codex skills](https://developers.openai.com/codex/skills/)
- [Codex persistent instructions](https://developers.openai.com/codex/guides/agents-md/)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Claude Code memory and instructions](https://code.claude.com/docs/en/memory)
- [Antigravity skills](https://antigravity.google/docs/skills/)
- [Antigravity persistent rules](https://antigravity.google/docs/rules/)
