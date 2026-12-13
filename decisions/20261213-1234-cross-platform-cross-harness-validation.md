# Cross-platform and cross-harness validation

**Date:** 2026-12-13

## Problem Description

Changes were made and validated for one OS and one agent harness only. The
Say input guard fix, for example, was built and tested for Factory Droid on
Ubuntu, while Agent Hub supports Linux, macOS, and Windows, and Factory
Droid, Devin CLI, and Claude Code. The user instructed that every change must
consider all already supported operating systems and all already supported
harnesses, introducing new roles where necessary and making them mandatory
validation in the change loop. The record filename and date use UTC.

## Decision

1. Every change is implemented for all supported operating systems and harnesses, not only recorded as a gap. The user clarified this after a first reading that only required consideration.
2. Add delegated AI roles: Linux validator, Factory Droid validator, Claude
   Code validator, and Devin CLI validator. The existing Windows and macOS
   owners become mandatory validators for their OS.
3. Adaptation and validation for each environment are delegated to its role holder, for example a subagent, which confirms with live evidence that the change works there. Each proposal and task needs a verdict from every validation role. A task
   closes only with evidence per role or an explicit owner TODO for an
   unreachable environment. No support is claimed without evidence.
4. A newly supported OS or harness gets its validation role before changes
   target it.

## Consequences

1. The overview constraints and roster carry the rule and roles. The root `AGENTS.md` is not changed, because the installer distributes it as global instructions for every user.
2. Unassigned Windows and macOS owners do not block Linux work; each change
   records their TODOs, as the [canonical executable decision](20261115-2209-canonical-integration-executables.md) already does.
