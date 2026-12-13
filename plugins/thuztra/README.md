# Thuztra skill for Claude Code

This plugin teaches Claude Code how to work with the Thuztra desktop app. Claude Code writes Python strategies. Thuztra backtests them on your computer with your own data, counts every try in a trial journal, and grades a run with up to nine curve-fit checks.

Thuztra is a research tool. It places no orders, has no broker connection, ships no market data and gives no investment advice. A backtest describes the past. A pass does not prove an edge.

## What it adds

- The `thuztra-backtest` skill: when to use Thuztra, the research method it enforces, the data contract, how to read the verdict, and what a pass does not prove.
- Nothing else. This plugin is text only. It has no Thuztra code and no binary.

## What the full workflow needs

The backtests run in the Thuztra desktop app, which is not part of this plugin:

1. Get the Thuztra desktop app. It is out now for Mac (Apple silicon), Windows (from the Microsoft Store) and Linux (a Debian package for Debian and Ubuntu, 64-bit). The Thuztra website links to each one.
2. Sign in with a free Thuztra Learn account.
3. Open a new thread in Thuztra and choose Claude Code for it.

The full steps are in Thuztra's agent setup guide on the Thuztra website.

## Privacy

This plugin sends nothing anywhere. The Thuztra app runs every backtest on your computer with your own data. The data flow page on the Thuztra website lists every place the app sends something, and what each one gets. Claude Code sends your files to Anthropic under Anthropic's own terms. The Thuztra privacy policy is on the Thuztra website.

## Docs

The Thuztra website has the agent setup guide, the reference docs, the methodology and the terms.
