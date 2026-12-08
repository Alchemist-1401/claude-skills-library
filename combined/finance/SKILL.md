---
name: finance
description: >-
  One command for financial modelling. Three-statement models, comparable company analysis,
  discounted cash flow valuation, leveraged buyout models and populating a pitch deck from financial
  data. Use whenever the user wants a financial model, forecast statements, a valuation, comps, an
  LBO or numbers placed into a pitch deck. Modelling help only, not investment advice.
---

# Financial modelling

{{common}}

## 1. Route

| Need | Read |
|---|---|
| Linked income statement, balance sheet, cash flow | `3-statement-model` |
| Comparable companies | `comps-analysis` |
| Discounted cash flow | `dcf-model` |
| Leveraged buyout | `lbo-model` |
| Fill a pitch deck template | `pitch-deck` |

A valuation normally builds on the three statements: do that first if there is no working model.

## 2. Rules

- Inputs come from the user or from a source you can cite with its date. Never invent a figure to fill a cell; mark it as an assumption.
- Calculations are live formulas, inputs are separate and visibly marked.
- The balance sheet balances, cash ties to the cash flow statement, and sensitivities are shown for the drivers that move the answer.
- The guides may mention paid data services. Use them only if the user already has one and asks.
- Present ranges, not false precision. This is modelling help, not investment, tax or accounting advice, and it never places a trade or moves money.

## 3. Finish

Recalculate, check the balance and tie-outs, spot-check formulas for hard-coded numbers, and list every assumption.
