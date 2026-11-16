# Update canonical integration-command guidance

**Decision:** [Canonical integration executables and explicit PATH activation](../../decisions/20261115-2209-canonical-integration-executables.md).

## What

Apply the four exact approved instruction edits to:

1. `skills/install-integration/SKILL.md` in this repository.
2. The installed `agent-hub-install-integration/SKILL.md` in the shared skills folder.

## Why

Make canonical executable exposure and explicit PATH activation part of the
shared installation contract, independently of optional aliases.

## How

1. Verify source and installed copies match apart from the documented name
   prefix and installation note; stop on unexplained differences.
2. In step 7, replace:

   ```text
   preserving relative paths. Do not create redundant bin links or wrappers.
   ```

   with:

   ```text
   preserving relative paths. For bundled tooling, require an integration
   ID matching `[a-z0-9][a-z0-9-]*` and an executable declared resource
   whose resolved path stays inside `tools/<id>/`. Expose it as
   `bin/<id>` in Hub home using a symlink; verify any required interpreter.
   Reuse matching managed links; stop on unmanaged or other-provider
   command, alias, or function collisions. Preserve selected aliases and
   defaults, but do not require aliases for canonical command lookup.
   Do not create duplicate wrappers or an installed-tool inventory.
   ```

3. Replace step 10:

   ```text
   10. New interactive Bash shells load Hub bootstrap through the installer's
       `~/.bashrc` hook; explain opening a new terminal, or sourcing it in the
       current shell, scripts, or shells without the hook.
       Aliases are not inherited by child processes. Noninteractive Bash requires
       alias expansion, and alias definitions must be loaded before the command
       using them is parsed. In an agent's noninteractive Bash, source bootstrap
       on its own line before the line that calls the alias.
   ```

   with:

   ```text
   10. New interactive Bash shells load Hub bootstrap through the installer's
       marked `~/.bashrc` hook. Verify the hook and deployed bootstrap;
       report missing activation rather than editing startup files.
       In an agent or non-interactive shell without Hub bin on PATH,
       source `${AGENT_HUB_HOME:-$HOME/.agent-hub}/bootstrap.sh` in that
       same shell before invoking the canonical executable. Children
       inherit PATH, not aliases. This does not update already-running
       or unrelated processes. Automatic activation remains limited to
       interactive Bash.
   ```

4. In step 11, after `output against the expected result.`, insert:

   ```text
   Run declared checks through the canonical executable, not an alias.
   Verify its intended target with aliases disabled and in fresh
   non-interactive and child-process shells after explicit initialization.
   Report OS-specific checks actually run; leave other-platform
   validation as TODOs for the corresponding OS owners.
   ```

5. Replace `Also give the user the alias command for use outside the agent.`
   with:

   ```text
   Give the user the canonical command and any selected optional aliases
   for use outside the agent.
   ```

6. Validate the source before updating the installed copy. Preserve installed
   naming and provenance. Verify exact source/installed parity afterward.
   Retain the unchanged tracked source baseline and its deterministic install
   transformations as the recovery reference; reverse only these edits if
   verification fails.
7. Do not change tool resources, bootstrap code, live command links, aliases,
   startup files, dependencies, models, or Integrations' tool skills. Its Q4
   handoff stays open for that project's own process.

## Acceptance criteria

1. The source contains exactly these four edits, with all other source
   instructions unchanged.
2. The installed copy matches the source after only the documented name-prefix
   and installation-note transformations.
3. Metadata and resource declarations are unchanged; numbered steps 1 through
   13 remain present. Source patch whitespace checks pass.
4. The guidance covers safe canonical entry points, optional aliases,
   same-shell bootstrap, inherited PATH, fresh-shell/child checks, and
   owner TODOs for untested platforms, while retaining installation approvals,
   native ownership, preservation, and rollback.
5. No live integration installation, resource execution, startup activation,
   unrelated source changes, commit, or push occurs.

## Prerequisites

1. The Q8 decision is accepted and recorded.
2. The user explicitly approved the exact wording for both source and
   installed copy after the separate preview.
3. Both copies are available and matched before editing.
4. Integrations Q4 is registered; changes to its tool skills are outside this
   task and are not prerequisites for this Agent Hub-only instruction update.

## Dependencies

None.

## Completion

**Date:** 2026-11-15
**Confirmed by:** AI (Skill maintainer, delegated)

1. **Exact approved edits, met:** A whole-document comparison against the
   tracked source baseline, applying only the four approved text replacements,
   matched the final source after whitespace normalization. No other wording
   changed.
2. **Installed parity, met:** The installed skill matches the final source
   byte-for-byte after only the documented name-prefix and provenance-note
   transformations.
3. **Metadata, structure, and formatting, met:** Frontmatter matches the
   original exactly, top-level steps remain 1 through 13, and the source
   patch passes `git diff --check -- skills/install-integration/SKILL.md`.
4. **Contract and safeguards, met:** Skill maintainer and Safety and
   validation reviewer checked canonical links, ID/resource containment,
   optional aliases, same-shell bootstrap, inherited PATH, fresh-shell and
   child-process checks, and OS-owner TODOs against the approved wording.
   The exact-edit comparison also confirms preservation of the other
   approval, native-ownership, preservation, and rollback instructions.
5. **Scope, met:** The live Hub bin directory remains absent. The only
   Integrations change is its registered issue in `open-issues.md`;
   tool skills are untouched. No integration resource was executed,
   live startup/alias configuration activated or edited, dependency/model
   changed, commit created, or push performed for this task.
6. **Boundaries:** This closes the instruction update only. Live command
   exposure and startup repair still need installation approval; Integrations
   Q4 and the Windows/macOS owner TODOs remain open. No roadmap milestones
   are defined, so no milestone progress or achievement is claimed.
7. **Sharing:** Records remain local; external sharing was not authorized.
