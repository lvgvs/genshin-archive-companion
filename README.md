# Genshin Archive Companion

[Türkçe](README.tr.md)

A complementary AI skill for [Genshin Archive](https://github.com/lvgvs/genshin-archive). It gives an assistant a workflow for using archived account data to answer Genshin Impact team, build, equipment and investment questions.

> [!NOTE]
> Developed with AI assistance from Hermes Agent using GPT-6.1 Sol. The instructions can improve an assistant's workflow, but cannot guarantee that it follows every rule or produces correct game calculations.

## What it does

- Reads relevant roster, build, history, tag and equipment data through your connected Genshin Archive MCP.
- Checks sources, timestamps and inventory coverage before treating data as current or complete.
- Compares owned gear before recommending more farming, checks shared equipment across teams and separates current results from uncertain upgrades.
- Requires executed code for derived numbers and a model suited to the character and question.
- Uses your stated goals, spending constraints, preferred characters, language and spoiler limits instead of a preset player profile.
- Allows explicitly requested tag operations only when the connected server exposes them, with readback verification.

The package contains Markdown instructions and packaging tests. It includes no account database, game assets, scanner, bundled damage calculator or MCP server. It does not install or change Genshin Archive.

## Requirements

Use an AI host that can load `SKILL.md` and its reference files and call Genshin Archive MCP. Numerical analysis also requires code execution, such as a Python sandbox or terminal. Mechanics-dependent recommendations need web research or current source material you provide.

The instructions use capability descriptions rather than Hermes-only tool names. This is a portability design, not a claim of tested support for every AI client. No client/version compatibility matrix has been established for this public package yet.

Without code execution, the assistant should give sourced facts and qualitative guidance rather than derived numbers. Without MCP, it should explain the missing connection and ask for an explicit export or the needed data. It must not claim that an export is a live archive connection.

## Setup

1. Set up Genshin Archive and connect its MCP through your AI host's supported connection settings. Follow the application's current documentation for the endpoint and authentication; do not paste credentials into a conversation or this repository.
2. Download this repository and keep `SKILL.md` and `references/` together. If your host supports skill folders, add this folder using that host's documented installation method. Otherwise provide the files through its supported instruction/file mechanism and ask it to read the references when needed.
3. Enable code execution for calculations and web research when current mechanics must be checked. Review the execution host's permissions before enabling tools.
4. Ask the assistant to list the profiles available through MCP and identify your intended account. Then try a read-only build or tag lookup before requesting changes.

Suggested first request:

> Use Genshin Archive Companion. Identify my account through MCP, read the relevant build and source date, and suggest improvements using my owned equipment. Execute any calculations in code. Do not change tags or refresh data unless I ask.

The skill instructions are in English; the assistant should answer in your language. If a needed goal, preference or account input is missing from the available data, it should ask you rather than invent a default. It should not require an unrelated questionnaire. The two READMEs cover the same setup and limitations.

## MCP updates

The assistant must inspect the currently exposed tool descriptions and parameter schemas. The reference lists familiar tool names as a starting point, not a frozen list of supported operations. New operations can be used if they are exposed and authorized. Renamed tools or changed data semantics may require a skill update.

Loading new tool definitions depends on your host. Updating the application alone does not prove that an existing conversation sees its new tools. The skill does not update itself or the application.

## Privacy and limits

Only fetch the account data needed for the task. Keep changing account records in the archive rather than a duplicate memory/database. Stable preferences may be remembered with permission under the host's policy.

An AI host may send tool results to its model provider. Self-hosting Genshin Archive does not by itself make the whole conversation local or private. Check the host/provider's data policy before sharing account data. Keep tokens, passwords and cookies out of prompts, generated scripts, logs and committed files.

Archived data can be stale or incomplete. Inventory imports and character snapshots can differ. Missing fields do not automatically mean zero, and an absent item does not automatically mean you do not own it.

Executed code can still use the wrong formula or assumptions. This package is not a simulator or a guarantee of optimal builds, exact farming outcomes or endgame clears. It provides no technical permission enforcement; the host and server remain responsible for tool access. It does not authorize in-game control, automatic account changes, imports or application development.

## Files

- `SKILL.md`: entry point, workflow and safety boundaries.
- `references/mcp-data.md`: account selection, data interpretation and authorized writes.
- `references/analysis.md`: calculation, equipment, team and investment rules.
- `tests/test_package.py`: offline packaging and regression checks, not a game-formula test suite.
- `NOTICE`: origin and attribution.
- `LICENSE`: MIT terms.

## Development

Run the offline checks from the repository root with Python 3:

```sh
python3 -m unittest discover -s tests -v
```

Keep both READMEs aligned. Do not add personal account data, hardcoded character formulas or host-specific credentials. Changes to this package do not update any separately installed personal skill.

## License

MIT. See [LICENSE](LICENSE) and [NOTICE](NOTICE). This community project is not affiliated with or endorsed by HoYoverse.
