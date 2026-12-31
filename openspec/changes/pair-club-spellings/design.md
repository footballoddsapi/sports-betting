# Design

## Context

`_map_odds_names` pairs the rosters of one league and season by spelling: identical names first, then the best
abbreviation above a score and a margin. A club the vendor spells two ways has two odds names and one statistics name,
and the pairing is one to one, so one spelling is left over. The OddsRelay source fixed this with a table of club names
keyed to football-data.co.uk.

## Goals / Non-Goals

**Goals:**

- Pair the second spelling of a club the roster pairing placed, for every source, with no table and no alias.
- Keep every pairing that holds today, and keep dropping a club nothing places.

**Non-Goals:**

- Pairing a club none of whose spellings the roster pairing places. That still takes an alias.
- Removing the second row of a match listed under two spellings. The dataloader pivots with `aggfunc='first'`, so it
  already keeps one.

## Decisions

### Fixtures confirm a spelling

For each odds name left over, the pass reads its odds rows whose opponent is paired. Each such row points at the
statistics matches of the same league and season with that opponent on the other side within 36 hours, the tolerance
the join already uses. The name pairs when the rows point at one club alone, and that club already has a spelling
paired. A row that points at no match, such as one the statistics lack, adds nothing. The pass repeats until it pairs nothing new, so a fixture of two second spellings pairs once one of
them has.

Alternative considered: pairing any left-over name on fixture evidence alone. It would pair `Utd of Manchester` and
`Spurs` with no alias, but it changes what the resolver promises, that it drops a club it cannot place rather than risk
a wrong one. Requiring a placed club keeps that promise.

### `Dundee` and `Dundee United`

The two meet different opponents on a given day, so a fixture names one of them. A spelling that points at both is
left unpaired.

### The OddsRelay source names clubs as the vendor does

With the table gone, `_score_name` compares the outcome names with the event's own team names, which the vendor spells
the same way within an event. The source still keeps one row per provider for a match listed twice under one spelling.

## Risks / Trade-offs

- A club whose every spelling is far from the statistics one still loses its matches until an alias is given. The
  OddsRelay maintainers measured 769 of 1,238 matches pairing with no table and no fixture pass, and they can measure
  again on the same window.
- The pass costs one scan of the leftover names' rows per league and season, which is small beside the join.
