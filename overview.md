# Overview

## Goal

Provide one shared collection of agent skills and general instructions for Factory Droid, Devin CLI, and Claude Code, with controlled discovery and management of skills from multiple repositories.

## Context

Agent Hub moved from linking one complete skills snapshot to a shared set of individually managed skills. This repository contains the installers, core skills, default source list, accepted decisions, and remaining research questions. The root `AGENTS.md` is the global instruction template the installer copies to every user; keep rules for this project in this overview instead.

## Scope

1. Install global instructions and shared skill links for supported clients on Linux/macOS and Windows.
2. Seed trusted Agent Hub core skills during setup. Use the management skill to browse, review, install, update, and remove skills afterward.
3. Keep source repositories unchanged and maintain the editable repository URL list separately from installed skills.
4. Keep current understanding here, unresolved questions in `open-issues.md`, accepted decisions in `decisions/`, and any future raw input artifacts unchanged in `inputs/`.
5. Install an integration's agent-facing skills, supporting resources, and tooling together, reusing suitable installed components. Completion requires the required skills to be installed and tooling verification to pass; report partial installation explicitly.
6. Expose bundled integrations through canonical executable commands in Hub `bin/`, independently of optional aliases. The installer creates that directory and adds a marked PATH block to Bash's selected login profile, retaining the interactive Bash bootstrap hook. Restart agents once from an initialized environment; later executable additions need no restart. The initial commands are `say` and `hello-world`; native tools remain OS-managed. Ubuntu is the current implementation environment; Windows and macOS are owner TODOs under Q5. See the [canonical executable decision](decisions/20261115-2209-canonical-integration-executables.md) and [persistent login PATH decision](decisions/20261116-0042-hub-bin-login-profile-path.md).

## Constraints

1. Preserve unrelated user data and settings; back up and verify legacy migrations before replacing active skills.
2. Review external sources and skills without executing them. Block unsafe or incomplete reviews and unresolved name collisions.
3. Require separate approval for non-core source additions and skill changes. Installing a skill does not authorize its later consequential actions.
4. Keep accepted decision records immutable. The later URL-only registry and trusted-core decisions narrow earlier decisions without editing them.
5. Use [purpose-based references and provider-led resource discovery](decisions/20261116-0143-purpose-based-cross-skill-references.md) when authoring or revising skills. Existing providers require an explicitly reviewed migration; the [ThinkForward-native rollout](decisions/20261116-0215-rollout-purpose-based-native-skills.md) covers the approved local native collection.
6. Implement every change for all supported operating systems (Linux, macOS, and Windows) and all supported agent harnesses (Factory Droid, Devin CLI, and Claude Code); recording a gap is not a substitute for doing the work. Delegate adaptation and validation for each environment to its validation role below, for example a subagent acting as that role, which confirms with live evidence that the change works there. Each proposal and task carries a verdict from every role (no concern, condition, objection, or not applicable with its reason); a task closes only with evidence from each role. Where a role has no holder or cannot reach its environment, the work stays open as that owner's TODO and is not reported as supported there. A newly supported OS or harness gets its validation role first. This rule lives here rather than in the root `AGENTS.md`, because the installer distributes that file as every user's global instructions.

## Driving Mode

1. **Mode:** AI-driven, confirmed by the user's explicit instruction on 2026-11-15.
2. **Delegation:** The AI chooses next actions, runs the issue-to-task lifecycle, makes non-reserved decisions, and carries out ready work within the recorded goal, scope, and constraints without per-phase approval.
3. **Reserved for the user:** Project direction and goal, scope changes, platform and technology choices, naming, milestone definitions and acceptance, irreversible or outward-facing actions, and any additional decision the user reserves. Existing requirements for explicit approval, including source additions and skill changes, remain in force.
4. **Milestones:** When all criteria are met, demonstrate the result to the user. A milestone is achieved only when the user confirms it.
5. **Reporting and stopping:** Report delegated decisions and progress briefly. Request input only for reserved decisions; stop when a milestone is ready for a demo, only reserved decisions remain, or no applicable action is left.
6. **Collaboration:** Team: Maxim Nikitin, project manager, and the AI technical role holders below. Windows and macOS follow-up work belongs to the corresponding OS owners, who have not yet been assigned.

## Contributing Roles

1. **Project manager:** Maxim Nikitin. Sets direction and accepts decisions, subject to the user's reserved decisions.
2. **Skill maintainer:** AI (delegated). Designs and reviews skill workflows.
3. **Installer maintainer:** AI (delegated). Handles platform setup, migration, and recovery.
4. **Safety and validation reviewer:** AI (delegated). Assesses skill sources and cross-platform behavior.
5. **Windows owner:** Not assigned. Mandatory Windows validator for every change; picks up the Windows command-exposure and native-validation TODO under Q5. Until assigned, each change records a Windows TODO. Platform-specific designs still need approval.
6. **macOS owner:** Not assigned. Mandatory macOS validator for every change; picks up the macOS command-exposure and native-validation TODO under Q5. Until assigned, each change records a macOS TODO. Native command collisions and platform-specific designs still need approval.
7. **Linux validator:** AI (delegated), on the local Ubuntu machine. Mandatory Linux validator for every change.
8. **Factory Droid validator:** AI (delegated). Mandatory validator of every change in Factory Droid.
9. **Claude Code validator:** AI (delegated). Mandatory validator of every change in Claude Code. `claude -p` removes `AskUserQuestion` even when `--tools` names it; test ask-tool hooks in an interactive session, for example driven with `npx -y tuistory`.
10. **Devin CLI validator:** AI (delegated). Mandatory validator of every change in Devin CLI. Print mode in a new folder needs `--respect-workspace-trust false`. Devin also runs `.claude/settings.json` hooks and sets `CLAUDE_PROJECT_DIR`; only `DEVIN_PROJECT_DIR` identifies Devin. Hooks run before Devin's input-schema check, so test with schema-valid input (options need `description`).

Harness validators check their harness on each OS they can reach; other OS and harness combinations are recorded as TODOs for the OS owners. See the [cross-platform and cross-harness validation decision](decisions/20261213-1234-cross-platform-cross-harness-validation.md).

## Open Questions

The remaining questions are tracked in [open-issues.md](open-issues.md).
