# tarpit-guard plugin

Some code is deliberately obfuscated to trap AI agents: reading or tracing it burns a huge number of tokens and leads nowhere. This plugin gives Claude a pre-flight check. Before Claude reads an unfamiliar file or repository, it can score the text 0-100 for deliberate anti-analysis obfuscation. If a file is flagged as hardened, Claude stops and tells you instead of spending your budget on it.

## What it adds

One skill, `tarpit-check`. It tells Claude when to run the check and what to do with the result. The plugin itself contains only instructions. The check is done by the open-source tarpit-guard command-line tool, which you set up separately by following the main project page.

## How to use it

Claude runs the check on its own before reading suspicious code. You can also ask, for example: "check this minified file for a tarpit before you read it" or "scan this repo for tarpits first". If a file is flagged, Claude skips it.

## What it runs and what data it sends

The skill asks Claude to use the tarpit-guard command if it is already available on your computer. If it is not, Claude tells you and does not set anything up without your agreement. The tool only reads the files you point it at and measures the shape of their text. It never runs, decodes or deobfuscates code, makes no network requests while it runs, and never stores or sends your data anywhere.

## License

MIT.
