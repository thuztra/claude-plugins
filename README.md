# Thuztra plugins for Claude Code

This repository is a Claude Code plugin marketplace with one plugin, `thuztra`. The plugin adds one skill, `thuztra-backtest`. The skill teaches Claude Code how to work with the Thuztra desktop app: check a data file, scan a strategy for look-ahead, run every backtest through Thuztra so each try is counted, and report Thuztra's curve-fit verdict without overstating it.

Thuztra is a research tool. It places no orders, has no broker connection, ships no market data and gives no investment advice. A backtest describes the past. A Robust verdict does not prove an edge.

## Install

```
/plugin marketplace add thuztra/claude-plugins
/plugin install thuztra@thuztra
```

## What is in it

- `plugins/thuztra/skills/thuztra-backtest/SKILL.md`: the skill, in plain Markdown.
- `plugins/thuztra/.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`: the manifests.

The plugin contains no Thuztra code, no binary and no MCP server. It is text only.

## What you need for the full workflow

The skill guides Claude Code through Thuztra's own tools (`lab_*`). Those tools come with the Thuztra desktop app, not with this plugin:

1. Install the Thuztra desktop app from https://thuztra.com/download. It is out now for Mac (Apple silicon) and Linux (.deb for Debian and Ubuntu, 64-bit). Windows is coming soon.
2. Sign in with a free Thuztra Learn account.
3. Open a new thread in Thuztra and pick Claude Code as the agent. Thuztra connects its tools itself.

Full setup: https://thuztra.com/agent-setup

Without the app, the skill can still explain the method, but no backtest runs.

## Docs

- Reference: https://thuztra.com/docs
- Methodology: https://thuztra.com/methodology
- What the app sends, and where: https://thuztra.com/data-flow
- Privacy: https://thuztra.com/privacy
- Terms: https://thuztra.com/terms

## License

Apache License 2.0. See `LICENSE`. This license covers the files in this repository only, not the Thuztra app.
