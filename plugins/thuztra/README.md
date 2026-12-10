# Thuztra skill for Claude Code

This plugin teaches Claude Code how to work with the Thuztra desktop app. Claude Code writes Python strategies. Thuztra backtests them on your computer with your own data, counts every try in a trial journal, and grades a run with up to nine curve-fit checks.

Thuztra is a research tool. It places no orders, has no broker connection, ships no market data and gives no investment advice. A backtest describes the past. A pass does not prove an edge.

## Install

```
/plugin marketplace add thuztra/claude-plugins
/plugin install thuztra@thuztra
```

## What it adds

- The `thuztra-backtest` skill: when to use Thuztra, the research method it enforces, the data contract, how to read the verdict, and what a pass does not prove.
- Nothing else. This plugin is text only. It has no Thuztra code and no binary.

## What the full workflow needs

The backtests run in the Thuztra desktop app, which is not part of this plugin:

1. Install the Thuztra desktop app from https://thuztra.com/download. It is out now for Mac (Apple silicon), Windows (from the Microsoft Store) and Linux (.deb for Debian and Ubuntu, 64-bit).
2. Sign in with a free Thuztra Learn account.
3. Open a new thread in Thuztra and pick Claude Code as the agent. Inside that thread, Thuztra gives Claude Code its own step-by-step instructions.

Full setup: https://thuztra.com/agent-setup

## Privacy

This plugin sends nothing anywhere. The Thuztra app runs every backtest on your computer with your own data. https://thuztra.com/data-flow lists every place the app sends something, and what each one gets. Claude Code sends your files to Anthropic under Anthropic's own terms. Thuztra privacy policy: https://thuztra.com/privacy

## Docs

- Agent setup: https://thuztra.com/agent-setup
- Reference: https://thuztra.com/docs
- Methodology: https://thuztra.com/methodology
- Terms: https://thuztra.com/terms
