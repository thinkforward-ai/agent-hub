# Prefer shared destinations for learnings

**Date:** 2026-12-13

## Problem Description

Q10: `integrate-learnings` gave no preference between `AGENTS.md` and shared
artifacts when recommending where a learning lands. A learning about
choice-gate option order was adopted into the global `AGENTS.md` in the
ninetiles project, and the user corrected it: "I prefer to not put things into
Agents.md - cause it is very special tuning for the particular project.
anything others can benefit from - should always go to skills or other durable
artifacts available". The user chose Proposal 1 on 2026-12-13. The record
filename and date use UTC.

## Decision

Add to the Review step of `skills/integrate-learnings/SKILL.md`, after the
scope sentence: "Prefer destinations others can benefit from, such as skills
or other shared durable artifacts; for a remote skill, that is its upstream
source. Recommend `AGENTS.md` only for tuning specific to one user or
project."

## Explanation

The existing rule already sends fixes for remote skills to their source, so
the preference composes with it. Verdicts: Skill maintainer no concern;
Factory Droid, Claude Code, and Devin CLI validators no concern, since all
three read the same shared skill text; OS validators not applicable to a
text-only change.

## Consequences

1. Reusable learnings reach everyone who uses the skill; each needs an
   upstream change or issue, which is slower than a local edit.
2. The installed `agent-hub-integrate-learnings` copy is updated to match.
