# Agent Hub

Shared agent skills and global instructions installed from one central copy.

## Install on Linux/macOS

```bash
curl -fsSL https://raw.githubusercontent.com/thinkforward-ai/agent-hub/main/bin/install.sh | bash
```

The installer makes a verified compressed backup before replacing a legacy skills layout. It does not need an extra flag.

## Install on Windows

```powershell
irm https://raw.githubusercontent.com/thinkforward-ai/agent-hub/main/bin/install.ps1 | iex
```

The installer makes a verified compressed backup before replacing a legacy skills layout. It does not need an extra switch.

## What the installer does

The installer downloads a clean snapshot, installs `AGENTS.md` directly at `~/.agent-hub/AGENTS.md`, seeds the editable `~/.agent-hub/sources.json` from the bundled [`sources.json`](sources.json), and links `~/.agent-hub/skills` to:

- **Skills:**
  - `~/.factory/skills` (Factory)
  - `~/.config/devin/skills` (Devin CLI)
  - `~/.claude/skills` (Claude Code)

- **Global Instructions:**
  - `~/.factory/AGENTS.md` (Factory)
  - `~/.config/devin/AGENTS.md` (Devin CLI)
  - `~/.claude/CLAUDE.md` (Claude Code, which reads `CLAUDE.md` instead of `AGENTS.md`)

Fresh setup installs Agent Hub core skills without prompts from the hardcoded official archive. Installed repository skills use `<repo-name>-<skill-name>` as both their folder and skill name (for example, `agent-hub-manage-skills` and `project-guide-open-question`). On Unix, Agent Hub sets installed skill directories to `755` and `SKILL.md` to `644`; Windows uses its inherited ACLs instead of Unix modes. Source repositories are unchanged. Existing instruction files that do not belong to Agent Hub are never replaced.
On Windows, creating instruction file links requires Developer Mode or an elevated shell.

The Unix installer creates `${AGENT_HUB_HOME:-$HOME/.agent-hub}/bin` for integration executable entry points. Each approved bundled integration installation exposes its canonical command there as a symlink to its existing resource under `tools/<id>/`; native dependencies remain OS-managed. Hub setup itself does not install integration commands.

For Bash, the installer selects the first existing readable login profile in Bash's order: `~/.bash_profile`, `~/.bash_login`, then `~/.profile`. If none exists, it creates `~/.profile`. It appends this marked PATH-only block without changing existing lines:

```sh
# >>> agent-hub PATH >>>
case ":${PATH-}:" in
    *":${AGENT_HUB_HOME:-$HOME/.agent-hub}/bin:"*) ;;
    *) PATH="${AGENT_HUB_HOME:-$HOME/.agent-hub}/bin${PATH:+:$PATH}" ;;
esac
export PATH
# <<< agent-hub PATH <<<
```

The installer also deploys the integration bootstrap to `~/.agent-hub/bootstrap.sh` when absent; a differing existing copy is left unchanged with a notice. It retains this separate `~/.bashrc` hook for interactive Bash and optional integration aliases:

```sh
# >>> agent-hub >>>
[ -f "${AGENT_HUB_HOME:-$HOME/.agent-hub}/bootstrap.sh" ] && . "${AGENT_HUB_HOME:-$HOME/.agent-hub}/bootstrap.sh"
# <<< agent-hub <<<
```

1. Before changing an existing startup file, the installer makes and verifies a backup under `~/.agent-hub/backups/`, adds a missing final newline, and preserves its original content. It prints the changed file and backup paths. Matching blocks are a no-op; modified, partial, duplicate, or symlinked startup files require review rather than being overwritten. A failed shell setup restores its startup-file changes and removes only the bin directory or bootstrap it created.
2. Start a new login environment and restart agents from that environment once. A running application cannot acquire a changed PATH retroactively; signing out and back in may be needed for desktop-launched applications. After an agent inherits Hub bin on PATH, adding executable files or symlinks there requires no further restart, including for child processes. Aliases are not required for command execution.
3. An already-running shell can instead source the bootstrap in that shell. zsh and PowerShell startup integration are not implemented. Windows and macOS native validation remain owner TODOs; the current validation environment is Ubuntu/Bash.
4. Remove each hook by deleting only its matching marked block. To skip both startup hooks while still creating Hub bin and deploying a missing bootstrap:

```bash
curl -fsSL https://raw.githubusercontent.com/thinkforward-ai/agent-hub/main/bin/install.sh | bash -s -- --no-shell-hook
```

## Migrating a legacy installation

Run the same installer command. For legacy skills, it verifies a compressed backup of the previous release and skill paths before switching to the new layout. Old skills, including `synced/`, are no longer active; recover them from the backup if needed. For an already-managed installation with a `current` link, it backs up that release and moves only instruction links, without changing installed skills. Existing `~/.agent-hub/.env` and source URLs stay in place. Only the two most recent installer-managed version backups are retained.

The legacy `.managed-by-agent-hub` ownership marker is removed after the new layout is verified. A modified ownership file is left untouched.

## After installation

Use the `agent-hub-manage-skills` skill to browse sources and to review, install, remove, or update skills. An existing unprefixed setup can be renamed through a reviewed, backed-up manager operation; rerunning the installer on the new layout ensures Hub bin, bootstrap, and Bash startup hooks without changing installed skills or integration commands. The service-synced `synced/` container is not renamed.

The design is recorded in [multi-source skill management](decisions/20261002-1759-multi-source-skill-management.md), [one-time migration](decisions/20261002-1831-one-time-skills-reset-migration.md), [URL-only source registry](decisions/20261002-2026-url-only-skill-source-registry.md), [safety review](decisions/20261002-2058-skill-source-safety-review.md), and [trusted core installation](decisions/20261002-2152-trusted-agent-hub-core-installation.md).

## Research structure

[overview.md](overview.md) records the current understanding of Agent Hub. [open-issues.md](open-issues.md) holds unresolved questions, while [decisions/](decisions/) holds immutable accepted decisions. Future raw input artifacts belong in `inputs/` and remain unchanged after capture.

## Instruction Hierarchy

Agent Hub follows this instruction hierarchy:

1. `~/.agent-hub/AGENTS.md` — Universal behavior (all projects)
2. `project/AGENTS.md` — Project-specific rules
3. `project/subdirectory/AGENTS.md` — Area-specific refinements

This ensures global Agent Hub instructions apply universally while allowing project-specific overrides.
