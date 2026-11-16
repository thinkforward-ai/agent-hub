# Canonical integration executables and explicit PATH activation

**Accepted by:** Maxim Nikitin (project manager)
**Date:** 2026-11-15

## Problem Description

Q8 asked whether integration commands should be executable commands on PATH
rather than available only through shell aliases.

1. The issue originated as a reviewed opinion from a ninetiles project
   session. An agent following Say's instructions encountered
   `say: command not found` (exit 127), then located and invoked its installed
   script directly.
2. The installation skill forbids redundant bin links or wrappers, but the
   existing bootstrap already adds Hub `bin/` to PATH when that directory
   exists. Nothing in the shared installation instructions creates the
   required command entry points.
3. Read-only inspection found no Hub `bin/`, inherited Hub PATH, marked
   Bash startup hook, or executable location for `say` or `hello-world`.
   The existing `~/.bash_aliases` loads only `aliases.sh`. No microphone or
   installed integration command was invoked during refinement.
4. Seven isolated Linux shell checks established that a bootstrapped alias
   works only in its parent shell, an executable link works without aliases
   and is inherited by fresh Bash and POSIX-shell children, repeated
   bootstrap does not duplicate PATH, and an uninitialized fresh shell still
   cannot find the executable. Fixtures covered spaces in paths and
   arguments and were removed. These are shell-contract checks, not
   completed integration-installation or cross-platform validation.
5. Say's model lookup resolves its script path, so a symlink preserves that
   resource lookup. Say's integration ID is `say`; hello-world's ID is
   `hello-world`, but its existing verification instructions use optional
   alias `hello`. Caller instructions therefore also need alignment.
6. Executable links do not retroactively change a running parent's PATH.
   The existing automatic startup contract covers interactive Bash only;
   scripts and agents without inherited Hub PATH must initialize their
   own invoking shell explicitly.
7. The [Integrations skill-led design](https://github.com/thinkforward-ai/integrations/blob/main/decisions/20261018-2243-skill-led-integration-design.md)
   forbids redundant bin commands, while its
   [bootstrap-hook decision](https://github.com/thinkforward-ai/integrations/blob/main/decisions/20261019-0034-bootstrap-hook-in-bashrc.md)
   reserves startup-file ownership to Agent Hub's marked Bash hook.
   Coordination must preserve immutable upstream decisions and respect
   the receiving project's authority.
8. One proposal was developed: canonical executables with explicit PATH
   activation. Its benefits are inherited executable lookup and reuse of
   bootstrap without wrappers, extra metadata, or an installed-tool
   inventory. Costs are one link per bundled command, coordinated caller
   changes, and continued explicit initialization where PATH is missing.
9. Installer maintainer (AI) required fresh-shell and child-process
   verification. Skill maintainer (AI) required canonical caller guidance
   and approval of exact skill edits. Safety and validation reviewer (AI)
   required collision blocking, preservation and rollback, and limited
   platform claims. The proposal incorporates those conditions. No
   unresolved technical objection or dissent was recorded.
10. Maxim Nikitin accepted proposal 1 with the clarification that Windows
    and macOS become explicit TODOs for their OS owners. He uses Ubuntu
    and cannot perform those native checks himself. He also confirmed
    team collaboration, with himself as project manager and AI technical
    role holders.

## Decision

1. Keep native tools in their normal executable locations. For bundled
   tooling in the existing Unix/Bash flow, expose its validated integration
   ID as an executable symlink in
   `${AGENT_HUB_HOME:-$HOME/.agent-hub}/bin` to its declared resource under
   `tools/<id>/`, preserving the resource-relative layout.
2. The initial canonical commands are `say` and `hello-world`. `hello`
   remains an optional shortcut. Optional aliases and default arguments
   do not determine whether the canonical command is available.
3. Reuse matching managed entries, require executable resources and
   valid interpreters, and reject unsafe IDs, escaping resource paths,
   unmanaged collisions, or another provider's selected name. Preserve
   existing aliases, defaults, tools, and unrelated content. A native
   command with the same spelling is not proof of the intended integration.
4. Reuse the existing bootstrap for PATH activation. Verify the
   installer-owned Bash hook and report missing activation, but do not let
   integration installation edit startup files. Agent calls without Hub
   PATH source the known bootstrap in that same shell; child processes
   inherit PATH and need no aliases.
5. Coordinate the Integrations design and canonical caller guidance
   through that project's own process. This narrows the no-bin rule only
   for necessary executable entry points; redundant wrappers and an
   installed-tool inventory remain unnecessary. Do not rewrite accepted
   historical records or claim an Agent Hub decision alone changes another
   project's accepted design.
6. Obtain separate approval for exact skill changes. Live migration,
   startup-hook repair, dependency changes, or other installation writes
   require their own preview, risk disclosure, and installation approval.
   Design acceptance alone authorizes none of those actions.
7. Verify intended executable lookup with aliases disabled, declared smoke
   checks, explicitly initialized fresh non-interactive shells, inherited
   child-process PATH, spaces in paths and arguments, repeat installation,
   existing aliases and defaults, collisions, and rollback.
8. Ubuntu is the available implementation and validation environment.
   Windows and macOS integration command exposure and native validation
   are explicit TODOs for the corresponding OS owners, tracked under Q5.
   No individual OS owner has been nominated. These TODOs do not require
   Maxim Nikitin to obtain or validate those operating systems, and do not
   block Ubuntu work or count as completed support.
9. Retain automatic interactive-Bash activation only. Do not infer new
   zsh, PowerShell, desktop-launch, or native macOS Say support from the
   Ubuntu design or checks. Platform-specific entry-point designs and
   any new startup integration remain unresolved until their owners
   investigate and obtain the necessary approvals.

## Explanation

1. Executables, unlike shell aliases, are available to processes that
   inherit their containing directory on PATH. Both command exposure
   and shell activation are required.
2. Native package ownership, installation approvals, resource containment,
   and preservation requirements remain unchanged.
3. The user's Windows/macOS clarification assigns follow-up responsibility
   to OS owners without inventing names, native evidence, platform-specific
   designs, or an unsupported deadline.
4. The four Q8 resolution points are settled: canonical executable
   exposure, optional aliases, hook and shell verification, and
   compatibility/ownership boundaries. Implementation and native-platform
   follow-ups are consequences, not evidence that deployment is complete.

## Consequences

1. Remove resolved Q8 from the unresolved issue register without reusing
   its ID. Keep Q4, Q5, and Q9 open and preserve their existing content.
2. Update the overview with the accepted command contract and confirmed
   team roster. List Windows and macOS owner roles as not assigned.
3. Add Windows and macOS owner TODOs under Q5, with native validation and
   unresolved platform design explicit. They are not ready executable
   tasks while owners, platform prerequisites, or designs are missing.
4. Preview the exact Agent Hub installation-skill and tool-caller changes
   for separate approval. Register the coordinated follow-up with
   Integrations as originating Agent Hub opinion, not as an imposed
   upstream decision.
5. No ready implementation task is created before required skill-change
   approval and cross-project prerequisites are satisfied. Afterward,
   prepare decision-linked tasks and execute Ubuntu work within the
   delegation and approved scope.
6. Live installed commands, aliases, startup files, dependencies, models,
   and installed skills remain unchanged by this record. No commit,
   push, publication, or other external sharing is authorized.
