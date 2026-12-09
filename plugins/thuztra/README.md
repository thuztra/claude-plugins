# Thuztra skill for Claude Code

This plugin teaches Claude Code how to work with the Thuztra desktop app. Claude Code writes Python strategies. Thuztra backtests them on your computer with your own data, counts every try in a trial journal, and grades a run with up to nine curve-fit checks.

Thuztra is a research tool. It places no orders, has no broker connection, ships no market data and gives no investment advice. A backtest describes the past. A pass does not prove an edge.

## Install

```
/plugin marketplace add thuztra/claude-plugins
/plugin install thuztra@thuztra
```

## What it adds

- The `thuztra-backtest` skill: when to use Thuztra, the order of its tools, the data contract, how to read the verdict, and what a pass does not prove.
- Nothing else. This plugin is text only. It has no Thuztra code and no binary, and it adds no tools or servers.

## What the full workflow needs

The skill uses Thuztra's tools (`lab_status`, `lab_open_project`, `lab_check_data`, `lab_register_idea`, `lab_scan`, `lab_backtest`, `lab_validate`, `lab_confirm`, `lab_confirm_result`, `lab_sign_in`). They come with the Thuztra app, not with this plugin:

1. Install the Thuztra desktop app from https://thuztra.com/download. It is out now for Mac (Apple silicon) and Linux (.deb for Debian and Ubuntu, 64-bit). Windows is coming soon.
2. Sign in with a free Thuztra Learn account.
3. Open a new thread in Thuztra and pick Claude Code as the agent. Thuztra connects its tools itself.

Full setup: https://thuztra.com/agent-setup

## Privacy

This plugin sends nothing anywhere. The Thuztra app runs every backtest on your computer with your own data. https://thuztra.com/data-flow lists every place the app sends something, and what each one gets. Claude Code sends your files to Anthropic under Anthropic's own terms. Thuztra privacy policy: https://thuztra.com/privacy

## Docs

- Agent setup: https://thuztra.com/agent-setup
- Reference: https://thuztra.com/docs
- Methodology: https://thuztra.com/methodology
- Terms: https://thuztra.com/terms
