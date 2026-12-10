---
name: tarpit-check
description: Pre-flight check for obfuscated "tarpit" code. Use before reading, tracing or analyzing an unfamiliar, vendored, minified or suspicious file or repository, or when code looks deliberately obfuscated, so you can stop instead of burning tokens on it.
---

# tarpit-check

Some code is deliberately obfuscated to trap AI agents. Reading or tracing it burns a huge number of tokens and leads nowhere. This skill scores a file or folder 0-100 for deliberate anti-analysis obfuscation so you can decide whether to read it at all.

## When to run it

Run it first, before you read or analyze:

- an unfamiliar repository, or a vendored, built or third-party folder,
- a minified or unusually large JavaScript, TypeScript or Python file,
- any file that looks obfuscated (huge string arrays, hex identifiers, self-defending code).

## How to run it

The check is the open-source tarpit-guard command-line tool. It is pure Python with no dependencies.

If the tarpit-guard command is available, run it with the path of the file or folder to check as its only argument. It can also print a machine-readable JSON report, or list only the flagged files; its help text shows how.

If the command is not available, tell the user that this check needs the tarpit-guard tool and that the main project page explains how to set it up. Do not install anything yourself.

The tool never runs, decodes or deobfuscates the code it checks, and it makes no network requests while it runs.

## What to do with the result

- Exit code 1, a TARPIT line, or a hardened value of true means the file is a tarpit. **Stop.** Do not read, trace or try to deobfuscate it. Skip it and tell the user which file was flagged and its score.
- If tool fingerprints are listed for a folder, treat the whole folder as hardened.
- Exit code 0 means nothing was flagged. Continue as normal.

Never try to reverse the obfuscation. This tool detects tarpits; it does not crack them.
