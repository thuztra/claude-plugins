# Thuztra skill for Claude Code

This plugin teaches Claude Code how to work with the Thuztra desktop app. Claude Code writes Python strategies. Thuztra backtests them on your computer with your own data, counts every try in a trial journal, and grades a run with up to ten curve-fit checks.

Thuztra is a research tool. It places no orders, has no broker connection, ships no market data and gives no investment advice. A backtest describes the past. A Robust verdict does not prove an edge.

## Install

```
/plugin marketplace add thuztra/claude-plugins
/plugin install thuztra@thuztra
```

## What it adds

- The `thuztra-backtest` skill: the order of the checks, the data and strategy contracts, the verdict wording, and what a verdict does and does not prove.
- Nothing else. This plugin has no MCP server, no binary and no Thuztra code.

## What the full workflow needs

The skill uses Thuztra's MCP tools (`lab_status`, `lab_open_project`, `lab_check_data`, `lab_scan`, `lab_backtest`, `lab_validate`, `lab_show`, `lab_export`, `lab_sign_in`). They come with the Thuztra app:

- The Thuztra desktop app for Linux (x86-64; Ubuntu 24.04 and 26.04). The Linux download is coming soon at https://thuztra.com/download.
- A free Thuztra Learn account to sign in.
- Claude Code connected to Thuztra's MCP server, which the app installs: `claude mcp add --scope user thuztra -- /opt/Thuztra/resources/engine/thuztra-mcp`
- The Thuztra window open: new strategy code needs your approval in Thuztra's Review changes screen before it runs.

## Privacy

This plugin sends nothing anywhere. The Thuztra app keeps your code, data and results on your computer, but it does connect to some servers, such as Thuztra's sign-in and membership check and public time-stamping servers. https://thuztra.com/data-flow lists every destination and what each one gets. Claude Code sends your files to Anthropic under Anthropic's own terms. Thuztra privacy policy: https://thuztra.com/privacy

## Docs

- Reference: https://thuztra.com/docs
- Methodology: https://thuztra.com/methodology
- Terms: https://thuztra.com/terms
