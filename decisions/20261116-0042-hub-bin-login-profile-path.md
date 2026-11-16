# Hub-only executables and persistent Bash login PATH

**Accepted by:** Maxim Nikitin (project manager)
**Date:** 2026-11-16

## Problem Description

1. The [Q8 decision](20261115-2209-canonical-integration-executables.md)
   established canonical executable entry points in Hub bin, but live
   commands and profile activation had not been installed.
2. Session `a1621250-9a0e-416c-9604-10d4ce142d49` loaded Say's usage
   skill, invoked plain `say`, and failed with exit 127. The same command
   lookup failure was reproduced without recording, using `say --help`.
3. A proposed compatibility link in an existing `.local/bin` was not
   approved. Maxim Nikitin instead selected Hub bin plus profile PATH,
   explicitly accepting a one-time agent restart for a simpler long-term
   design. He confirmed proceeding and then answered `Allow` after the
   exact shared-skill edits, affected live files, risks, and non-recording
   verification were previewed.
4. An isolated installer regression suite passed 17 tests before live
   approval. It covers fresh and existing setup, both migration paths,
   profile precedence, preservation and backups, repeat setup, opt-out,
   spaces, collision refusal, rollback, real login-shell activation, and
   dynamically added commands in a running shell and its children.

## Decision

1. Use only `${AGENT_HUB_HOME:-$HOME/.agent-hub}/bin` for bundled integration
   executable entry points. Expose installed resources by symlink; do not
   duplicate programs, add compatibility links to other bin directories,
   move payloads into `.local` or `.config`, or wrap native dependencies.
2. Agent Hub's Unix installer creates bin even when empty, including on
   an already-configured installation. Approved integration installation
   publishes canonical executable names there; Hub setup itself does not
   discover, install, or update integration commands.
3. The installer owns a PATH-only marked block in Bash's first existing
   readable login profile, in order `.bash_profile`, `.bash_login`,
   `.profile`; create `.profile` if none exists. The block exports Hub bin
   on PATH without duplication and preserves the existing profile content.
4. Retain the separate marked `.bashrc` bootstrap hook for interactive
   Bash and optional aliases. Before changing an existing startup file,
   create and verify its backup. Preserve matching blocks, stop for
   conflicting or malformed blocks and symlinked startup paths, and restore
   shell-setup changes on failure. `--no-shell-hook` skips both hooks while
   still creating bin and deploying a missing bootstrap.
5. Restart agents once from an initialized terminal or login environment.
   A running process cannot acquire a changed parent PATH retroactively.
   After it inherits Hub bin on PATH, new executable entries in that
   directory are discoverable on subsequent invocations, including by
   child processes, without further restarts.
6. Until an existing shell is restarted, it may explicitly source the
   known bootstrap. Do not promise that the old uninitialized environment
   already resolves plain `say`.
7. Apply the exact approved shared installation-skill ownership and
   activation wording to source and installed copy. No Say caller change
   or mandatory absolute-path invocation is needed for the accepted
   restart-and-inherit contract.
8. The approved live setup creates canonical `say` and `hello-world`
   symlinks to the already-installed executable resources, adds the
   backed-up `.profile` and `.bashrc` blocks through the local installer,
   and performs non-recording verification. Reuse native dependencies,
   models, aliases, and resources unchanged.
9. No microphone recording, downloads, package installation, elevated
   privileges, commit, push, or external sharing is authorized by this
   approval. Windows and macOS remain explicit owner TODOs under Q5;
   zsh and PowerShell startup integration is not inferred.

## Explanation

1. PATH is an inherited list of directories, not a fixed list of executable
   files. Persistent directory activation and executable exposure are
   separate steps; both are needed for plain commands in fresh agents.
2. The one-time restart deliberately avoids maintaining extra compatibility
   links or depending on every tool invocation to refresh shell state.
3. This extends the earlier startup ownership boundary only to the marked
   Bash login-profile PATH block. Integration-installation skills still
   do not edit startup files. Historical decisions remain unchanged.
4. Adding a user-controlled directory to PATH can shadow commands. Check
   command ownership and collisions before exposing entries. Arbitrary
   hardware availability and agents that discard their inherited PATH
   are not guaranteed by this command-discovery contract.

## Consequences

1. Update the installer, README, regression tests, shared skill, and overview
   to describe the accepted Hub-only activation contract.
2. Perform only the approved local setup and record the live verification
   evidence in its task. An unchanged old agent environment is expected
   to need the agreed one-time restart.
3. Keep Integrations Q4 open for its project's own design/caller
   reconciliation. This Agent Hub decision does not rewrite that
   project's accepted records or authorize changes to its tool skills.
4. Keep Q5's Windows/macOS owner TODOs and all unrelated work unchanged.
