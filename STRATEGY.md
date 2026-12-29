# Neptu Steady FX strategy notes

Objective: maximize annualized MPPM(gamma=10) over five forex trading-day
splits. The variance penalty is steep, so this bot trades for steadiness,
not for a lottery ticket.

- Universe: EUR-USD, GBP-USD, AUD-USD, USD-CAD (Kraken pairs on predicted.gg).
- Signal: fast vs slow moving-average momentum on 60-second Kraken mid prices,
  with a wide 0.045% deadband so noise does not churn fills.
- Direction: long or flat only; a bearish signal closes, never shorts.
- Sizing: each pair capped at 8% of equity, so gross exposure stays near or
  below a third of the account even when all four pairs agree.
- Attribution: every race order carries client_order_id mf1.<commit8>.<n>.
- Market hours: no orders during the daily 16:55-17:15 New York pause, the
  New Year closure, or the weekend; open positions ride through closures and
  are scored at the final 17:00 cut on January 4.
- Risk rule of thumb: a quiet week slightly above cash beats a heroic week
  with a deep drawdown, because gamma=10 punishes swings quadratically.
