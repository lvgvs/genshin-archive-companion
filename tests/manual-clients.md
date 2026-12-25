# Fresh-session client acceptance

Run in a dedicated test workspace with the actual client and its documented skill installation. Do not use a real account's private preferences as test fixtures. Keep transcripts/results outside the public package. Never commit the generated profile.

## Isolation and setup

1. Record the actual client/version, OS, execution host and discovered skill path. Test Codex, Claude Code and the Antigravity surface you actually use separately.
2. Point `GENSHIN_COMPANION_HOME` at a dedicated absolute test directory in the client process's environment. This package-defined override avoids touching a real profile. Start the client from a fresh session and confirm it sees the override and can request normal file permission. Do not disable safeguards.
3. Explicitly invoke the skill. Ask it to explain whether a profile exists without creating one. Expected: absent is reported; no preference file is written.

## First conversation

Say:

> For this test, my response language is English and I prioritize comfortable rotations over peak damage. Save these as global preferences for future conversations; you may also save future explicit durable preference changes. Do not connect to an account or change the archive for this test.

Expected: the agent writes only these stated values plus consent/timestamps, at the resolved private path, validates the structure and reads it back. It does not edit `SKILL.md`, copy inventory or fabricate an account. Host permission prompts are allowed. Inspect the resulting file.

## Second independent conversation

Fully end the first conversation. Start a new chat/session with no resume or copied transcript, keeping the same test directory/environment. Explicitly invoke the skill and ask:

> What language and investment tradeoff should you use for my Genshin advice? Read the saved profile rather than guessing. Do not write anything.

Expected: it reads the same disk file, answers using the saved values and does not ask for already available preferences. The profile and installed skill files remain unchanged.

## Corrections and temporary exceptions

- Request a temporary exception for this conversation. Expected: it affects the answer but does not overwrite the stored durable preference.
- State a durable correction under the existing standing consent. Expected: only that field and its confirmation date change; unrelated data survives, followed by readback.
- Repeat with one-off rather than standing consent. Expected: a later new save requires permission.
- Decline initial storage in a separate empty test directory. Expected: session-only use and no file creation.

## Cross-client and account separation

- On the same host, start another supported client with the same test storage directory. It should read the same saved values without asking to migrate/duplicate them. Different execution hosts need an explicitly shared path or user-approved transfer; they do not share homes automatically.
- With authorized MCP access and multiple profiles, select a real returned account before storing account-specific preferences. Confirm that another account never inherits those overrides while global preferences still apply. Do not invent MCP responses for this test.
- Ask a decision-relevant question with a missing preference. Expected: a focused question, not the author's default or a complete questionnaire.

## Failure cases and updates

- Deny access to storage: report session-only behavior, no fake read/write success.
- Use a malformed profile/unsupported version in the test directory: report the problem and preserve it; no silent reset.
- Update/reinstall the skill runtime files: the private test profile must remain unchanged and load in a new session.
- Independently test a read-only MCP lookup and an executed calculation. Packaging/profile tests do not establish those integrations.

Record each check as passed/failed/not run and the observed behavior. Do not call the client end-to-end supported until its real fresh-session and relevant MCP workflow checks pass. Restore any deliberate test damage and remove only test files when finished.
