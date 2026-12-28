# Genshin Archive Companion

[Türkçe](README.tr.md)

> [!NOTE]
> Developed with AI assistance from Hermes Agent using GPT-6.1 Sol. An assistant can still miss instructions or use the wrong formula. Check its assumptions before relying on a recommendation.

A complementary AI skill for [Genshin Archive](https://github.com/lvgvs/genshin-archive). It guides an assistant through using your archived account data for Genshin Impact teams, builds, equipment comparisons and investment plans.

## What it does

- Reads the relevant characters, builds, history, tags and equipment through Genshin Archive MCP, checking dates and data coverage.
- Compares gear you own before recommending more farming and checks whether teams need the same equipment.
- Reads your materials and upgrade costs from Genshin Archive when you plan levels and talents, and checks artifact locks before suggesting pieces to discard.
- Requires the assistant to run calculations in code and choose formulas that fit the character and question.
- Separates current results from uncertain upgrades and best-case outcomes.
- Uses your goals, spending limits and spoiler preferences. If a needed detail is missing, it asks you.
- Reads character groups such as favorites from your Archive tags. When you mention a lasting group, it offers to add the character to a matching tag or to create one with a description.
- Checks the available MCP tools before a tag change, makes it only after you agree, then reads the result back to verify it.

The package contains skill instructions, an empty preference-profile template and schema, and offline tests. You supply the Genshin Archive connection and the assistant's tools. It includes no game assets, scanner or bundled damage calculator, and does not install or modify Genshin Archive.

## Requirements

Your AI client needs to read `SKILL.md` and its reference files and call Genshin Archive MCP. Calculations need a code execution tool, such as a Python sandbox or terminal. Advice about game mechanics also needs web research or current sources you provide.

[Client setup](references/clients.md) lists the documented skill locations for Codex, Claude Code, Antigravity and Hermes. A user tested preference loading in a new Codex conversation, consent boundaries and calculations using MCP data. Other scenarios and clients have not been tested. The instructions describe required capabilities without depending on Hermes tool names.

If code execution is unavailable, the assistant should give sourced facts and qualitative advice without calculating numbers itself. If MCP is unavailable, it should ask for the needed data or an export and identify that export as a dated source.

## Setup

1. Connect Genshin Archive MCP in your AI client's connection settings. Follow Genshin Archive's [Assistant setup](https://github.com/lvgvs/genshin-archive#assistant-setup) for the endpoint and authentication. Keep credentials out of chat and this repository.
2. If your client can download repositories and write local files, you can ask it to install the skill in chat: “Install the complete skill from https://github.com/lvgvs/genshin-archive-companion in the correct skill directory for this client, including its references and resources. Verify the installed files and tell me whether I need to open a new conversation to use it.” Installation depends on the client's tools and permissions. You can also use its documented installation method. Keep `SKILL.md`, `references/` and `resources/` together. If the client has no skill-folder support, provide these files through its instruction or file mechanism.
3. Allow code execution for calculations and web research when needed. Review the tool permissions before enabling them.
4. Ask the assistant to identify your account through MCP. Start with a read-only build or tag lookup before requesting changes.

In Hermes, background self-improvement and curator edits can change the installed instructions over time. If you want to keep the upstream version unchanged, you can lock the skill. See the [Hermes lock instructions](references/clients.md#hermes-skill-lock).

For example:

> Use Genshin Archive Companion. Identify my account through MCP, read the relevant build and its source date, and suggest improvements using equipment I own. Run any calculations in code. Do not change tags or refresh data unless I ask.

The skill is written in English. The assistant should answer in your language and ask focused questions when a missing goal, preference or account detail affects the answer. You do not need to fill out a full questionnaire.

## Persistence across conversations

With your permission, the assistant saves stable preferences in a separate `profile.json` file under `~/.genshin-archive-companion/` on its execution host. The optional `GENSHIN_COMPANION_HOME` environment variable selects another absolute directory. The [profile protocol](references/persistence.md) tells the assistant how to load and update that file.

At each new invocation, the assistant reads the saved preferences instead of relying on the previous chat. It asks before creating a profile, saves only approved preferences and leaves unknown fields empty. Account-specific preferences stay separate. Builds, inventory and character groups remain in Archive. The profile keeps only characters you want but don't own yet, because those can't be tagged.

Codex, Claude Code and Antigravity can share a profile if they can access the same directory. Separate computers, WSL, containers and cloud sessions do not share files automatically. If file access is denied, the assistant must explain that preferences will apply only to the current session.

Keep the profile outside the installed skill and source checkout so updates do not overwrite it or put it into Git. Installing the package does not create a player profile, change client settings or connect MCP automatically. Optional routing instructions are described in [client setup](references/clients.md).

Use the [client acceptance checklist](tests/manual-clients.md) to test saving preferences, reading them in a new conversation, changing them and sharing them between clients. Offline tests cannot establish whether an AI client follows these instructions.

## MCP updates

The assistant checks the connected server's current tool descriptions and parameter schemas. Tool names in the reference are starting points. New operations can be used when the server exposes them and you authorize them. Renamed tools or changed data meanings may require a skill update.

Your client controls when new tool definitions become available. Updating Genshin Archive does not prove that an open conversation has loaded them. This skill updates neither itself nor the application.

## Privacy and limits

The assistant should fetch only the data needed for your question. Keep changing account records in Archive and approved stable preferences in the private profile. Do not commit that profile or store it in the installation folder.

Your AI client may send tool results to its model provider. Self-hosting Genshin Archive does not make the whole conversation local. Check your client's and provider's data policies before sharing account data. Keep tokens, passwords and cookies out of prompts, generated scripts, logs and committed files.

Archived records can be old or incomplete. Inventory imports and character snapshots may describe different dates. An absent field may be unknown rather than zero, and an absent item may still be something you own.

Code can execute correctly while using the wrong formula. The skill does not guarantee optimal builds, farming results or endgame clears. Tool permissions remain the client's and server's responsibility. The instructions grant no permission to control the game, change account data automatically, import files or develop the application.

## Files

- `SKILL.md`: main workflow and boundaries.
- `references/mcp-data.md`: account selection, data interpretation and authorized writes.
- `references/analysis.md`: calculations, equipment, teams and investment decisions.
- `references/persistence.md`: profile storage, consent and updates.
- `references/clients.md`: client setup and verification status.
- `resources/profile.example.json`, `resources/profile.schema.json`: empty profile template and schema.
- `tests/`: offline checks and the manual client acceptance checklist. These do not test game formulas.
- `NOTICE`: origin and attribution.
- `LICENSE`: MIT terms.

## Development

Run the offline checks from the repository root with Python 3.9 or later:

```sh
python3 -m unittest discover -s tests -v
```

Update both READMEs together. Keep personal account data, hardcoded character formulas and client credentials out of the package. Updating this repository does not update separately installed personal skills.

## License

MIT. See [LICENSE](LICENSE) and [NOTICE](NOTICE). This community project is not affiliated with or endorsed by HoYoverse.
