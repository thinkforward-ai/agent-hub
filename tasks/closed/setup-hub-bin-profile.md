# Set up Hub bin and persistent Bash PATH

**Decision:** [Hub-only executables and persistent Bash login PATH](../../decisions/20261116-0042-hub-bin-login-profile-path.md).

## What

Implement and activate the approved Hub-only executable directory and Bash
startup integration, and synchronize the approved shared-skill wording.

## Why

Fix the reproduced Say exit-127 command lookup failure for agents restarted
into the configured environment, without compatibility links or per-command
restarts as new executables are added.

## How

1. Keep the tested Unix installer and README changes. Run
   `python3 tests/test_shell_setup.py -v` and `bash -n bin/install.sh`.
2. In source and installed installation skill, replace the startup ownership
   sentence with:
   `Agent Hub's installer owns the marked Bash login-profile PATH block and`
   `~/.bashrc bootstrap hook.` Preserve the inline code formatting of `.bashrc`.
3. Replace that skill's step 10 with the approved wording:

   ```text
   10. New Bash login shells receive Hub bin on PATH through the installer's
       marked block in the first readable login profile: `~/.bash_profile`,
       `~/.bash_login`, or `~/.profile`. Interactive Bash also loads the
       bootstrap hook in `~/.bashrc`. Verify both hooks and the deployed
       bootstrap; report missing activation rather than editing startup files.
       Restart agents from an initialized login environment once after setup.
       Executables added to Hub bin then need no further restart.
       In an existing agent or non-interactive shell without Hub bin on PATH,
       source `${AGENT_HUB_HOME:-$HOME/.agent-hub}/bootstrap.sh` in that
       same shell before invoking the canonical executable. Children
       inherit PATH, not aliases. Startup integration remains limited to Bash.
   ```

4. Recheck live target ownership and profile precedence before writes. Stop
   if the selected profile or command collision conditions differ from the
   approved plan.
5. Run the local installer on its already-configured path, with explicit
   HOME and client/Hub paths. Verify existing `.profile` and `.bashrc` receive
   backups and preserve all original bytes before the appended blocks.
6. Publish `say` and `hello-world` as symlinks in Hub bin to their installed
   executable resources. Reuse matching links and refuse conflicting
   entries. Do not add any links outside Hub bin.
7. Run non-recording checks in a fresh login environment and alias-free
   children: intended-command lookup, `say --help`, and hello-world output
   with and without a spaced argument. Prove dynamic command discovery
   with a temporary executable added only after PATH activation, then
   remove the temporary probe.
8. Rerun setup and verify no startup-file changes, duplicate PATH entries,
   or unnecessary backups. Leave live models, aliases, native dependencies,
   and integration resources unchanged.
9. Preserve the unchanged original startup contents for rollback until
   checks pass. On failure restore only this setup's startup changes and
   remove only its created links or empty directory. Report any conflict
   instead of overwriting concurrent or unrelated work.

## Acceptance criteria

1. All 17 isolated regression tests, Bash syntax, and changed-file whitespace
   checks pass.
2. Source and installed shared skills match after only documented prefix
   and provenance transformations; both contain exactly the approved
   ownership sentence and step 10.
3. The live profile and Bash hook match the generated blocks, verified
   backups retain the original contents, and canonical symlinks resolve to
   the existing resources.
4. Fresh login and alias-free child shells run Say help and hello-world
   successfully through PATH, including argument forwarding with spaces.
5. A shell that already inherited Hub bin finds a subsequently added
   executable and its children can execute it, without restarting or
   re-sourcing startup files.
6. Repeat setup preserves startup bytes and timestamps and creates no extra
   backups; resource/model/alias contents are unchanged.
7. No compatibility link, microphone recording, download, package install,
   privilege change, commit, or push occurs. Report the one-time restart
   requirement and OS-owner TODOs honestly.

## Prerequisites

1. The stakeholder approved the design, exact shared-skill wording, and live
   installation preview with `Allow`.
2. `.profile` is the selected readable login profile and is not a symlink.
3. Both integration resources are installed and executable, native
   dependencies are available, and both Say model hashes match their
   declared values.
4. The existing shared skill matches source except for documented install
   transformations; no command collision exists.

## Dependencies

None.

## Completion

**Date:** 2026-11-16
**Confirmed by:** AI (Installer maintainer, delegated)

1. **Regression checks, met:** The final delivered source passed all 17
   `tests/test_shell_setup.py` tests in 0.985 seconds, `bash -n bin/install.sh`,
   and scoped changed-source `git diff --check`. The tests include real
   login-profile activation, fresh/existing installs, both migration paths,
   profile precedence, spaces, backups, opt-out, collision refusal,
   modified/symlinked startup protection, rollback, and dynamic discovery.
2. **Approved skill changes, met:** A whole-document comparison confirmed
   only the approved ownership and step-10 wording changed from the
   previously installed skill. Metadata is unchanged. Final source and
   installed copy match exactly after the documented name-prefix and
   provenance-note transformations.
3. **Live setup and backups, met:** The approved local installer created
   Hub bin and appended the verified blocks while preserving the original
   startup bytes. Original contents were verified against
   `~/.agent-hub/backups/.profile-20261116-004510-dU4l9v` and
   `~/.agent-hub/backups/.bashrc-20261116-004510-PbG7lR`.
   Canonical `say` and `hello-world` symlinks resolve to their existing
   resources under Hub `tools/`.
4. **Real command paths, met:** With aliases disabled, a fresh login shell
   resolved both intended Hub commands, `say --help` returned zero, and
   hello-world returned its expected default and spaced-argument output.
   Fresh non-login Bash and POSIX-shell children inherited PATH and ran
   Say help and hello-world successfully.
5. **Dynamic discovery, met:** After the live test shell initialized PATH
   and confirmed a unique probe command was absent, a temporary executable
   symlink was added to Hub bin. That same shell and its child immediately
   executed it with expected arguments, without restart or re-sourcing.
   The probe and its temporary resource were removed.
6. **Repeat setup and preservation, met:** A second live setup preserved
   startup/bootstrap bytes and modification timestamps and the complete
   backup-file set. Hashes of both scripts, aliases, bootstrap, and both Say
   model files matched before and after activation. Both model hashes also
   matched their declared values.
7. **Scope and honest limits, met:** No compatibility links outside Hub,
   recording, downloads, package changes, privileges, commits, or pushes
   occurred. The original running agent environment still returned exit
   127 for bare `say --help`, confirming it needs the agreed one-time
   restart; initialized fresh environments passed. Windows/macOS owner
   TODOs and Integrations Q4 remain open. Microphone operation was not
   retested.
8. **Milestones and sharing:** No roadmap milestones are defined, so none
   is claimed achieved. Records remain local; external sharing was not
   authorized.
