---
name: thuztra-backtest
description: Use when the user wants to backtest a Python trading strategy on their own CSV or Parquet price data with the Thuztra desktop app, or asks whether a backtest result is curve-fit. Covers when Thuztra fits, how to set it up, the research method it enforces (register the idea, count every try, one held-back check), the data contract, how to read the verdict, and what a pass does not prove. Do not use for live trading, orders or investment advice.
---

# Backtesting with Thuztra

Thuztra is a desktop app for backtesting trading strategies written in Python, on the user's own computer with the user's own data. It logs every try in a trial journal and grades the result with up to nine curve-fit checks. You (the coding agent) write the strategy as a Python file. Thuztra runs it, counts it and gives the verdict.

Thuztra is a research tool. It places no orders, has no broker connection, ships no market data and gives no investment advice. A backtest describes the past. It is not a track record and not an achievable return.

## When to use Thuztra

- The user has a trading strategy in Python, or wants you to write one, and wants to backtest it on their own computer.
- The user wants to know whether a backtest result is curve-fit.
- The user has price data as CSV or Parquet files, or a data provider key you can use to get it.

## When not to use Thuztra

- There is no market data and no data provider key. Thuztra ships no market data.
- The user wants live trading, orders or a broker connection. Thuztra places no orders.
- The user wants investment advice, tips or signals. Thuztra gives none.
- The user wants proof that a strategy works. A pass does not prove an edge.

## Setup

1. The user gets the Thuztra app. It is out now for Mac (Apple silicon), Windows (from the Microsoft Store) and Linux (a Debian package for Debian and Ubuntu, 64-bit). The Thuztra website links to each one.
2. The user signs in to Thuztra with a free Thuztra Learn account. Every account gets 10 free backtests a month.
3. The user opens a new thread in Thuztra and chooses Claude Code for it.
4. The full steps are in Thuztra's agent setup guide on the Thuztra website.

Outside a Thuztra thread you can still explain the method below and prepare the data and the strategy file, but no backtest runs.

## The method Thuztra enforces

1. Check the data first. Thuztra refuses a backtest on data with a blocking problem, so fix the data before you test.
2. Register the idea and its economic reason before you test it. Thuztra then holds back the last half of the data file for the final check and counts every try under the idea.
3. Run every backtest through Thuztra, never in your own shell, so every try is counted. Every parameter set is one trial: a grid of 200 adds 200. Thuztra scans the code for look-ahead and other leaks before it runs it.
4. Validate with Thuztra's own trial count to get the verdict. Only Thuztra's validation sets a verdict.
5. Confirm once. Each idea gets one counted shot on the held-back half: Thuztra runs your best run's exact code and parameters there, with no tuning, and grades it Promising or Not supported. Every shot on the same rows raises the bar for the next.

## Data contract

- Thuztra ships no market data. The user brings price files, or you get prices with the user's own data provider key and clean them.
- Formats: CSV or Parquet.
- Layouts: one symbol per file (a time column plus open, high, low, close and volume); many symbols in one long file (a time column, a symbol column and the price columns); or a wide file (a time column plus one close-price column per symbol).
- Size: one file up to 256 MB, 5 million rows and 1,000 columns.
- These problems stop a run: duplicate timestamps, prices of zero or below, broken bars (such as a high below the low), and rows out of time order. Smaller problems come back as warnings, and the run goes on.
- Extra data (sentiment, fundamentals, on-chain metrics) goes in extra columns of a one-symbol file or a long file. Do not add extra columns to a wide file: there every number column is read as a close price.
- Keep the data point in time: keep delisted symbols, use the index members on each date, and stamp each value with the date it became known.

Engine defaults: a signal fills at the open or the close of a later bar, never on its own bar. Costs are 5 bps commission + 5 bps slippage per trade; the borrow fee on shorts is 0 by default, and you can set it. A grid holds up to 200 parameter sets in one call.

## Reading the verdict

- The verdict is Robust, Not proven yet, Not robust (with the count of failed checks) or Not validated.
- A warning counts as a failed check. A check that did not run never counts as a pass.
- The checks: Probabilistic Sharpe, Minimum track record length, Deflated Sharpe, Overfitting (PBO), Monte Carlo luck check, Walk-forward, Purged cross-validation, Parameter stability and Beats benchmark. Some need two or more parameter sets or more bars.
- Every failed check shows its evidence and links to a free lesson on Thuztra Learn. Give the user the link.

## What a pass does not prove

- A pass does not prove an edge. Thuztra judges only risks that show in the user's data. A rare crash that never appears cannot be graded. Say this when you report a Robust verdict.
- A quiet look-ahead scan does not prove the code is free of look-ahead bias. The scan finds clear leaks, not every subtle one.
- Results depend on the data. A universe of today's survivors makes the past look better than it was.
- Execution inside a bar, order-book depth and market impact are not modelled. Results are before tax.

## Rules

- Do not tell the user a strategy is good unless Thuztra's validation returned Robust.
- After "Not robust", do not tune more on the same data. Each new try raises the bar. Tell the user what failed.
- Report the verdict as Thuztra states it, with the number of tries in the trial journal. Do not call a strategy proven.
- Never describe Thuztra as placing trades, connecting to a broker, or giving advice, tips or recommendations.
- Quote backtest numbers with their data window and costs. They describe the past.

## Sources

- Thuztra's agent setup guide, on the Thuztra website
- Thuztra's methodology page, on the Thuztra website
- Thuztra's summary for AI agents, on the Thuztra website
