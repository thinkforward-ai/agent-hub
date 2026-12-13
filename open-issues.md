# Open Questions

This file contains only unresolved questions that currently require investigation or a decision.

**Next question ID:** Q12

## Q4: Upstream skill contributions

### Question

How should Agent Hub help a user contribute improvements to a skill's original repository when its source is identifiable?

### Why It Matters

Skills may come from project or third-party repositories; changes should be directed to their actual maintainers rather than silently diverging in the local installation.

### Context

Follow-up to [multi-source skill management](decisions/20261002-1759-multi-source-skill-management.md) and [URL-only skill source registry](decisions/20261002-2026-url-only-skill-source-registry.md).

### Constraints

- Use the installed skill's `source` URL when present; no exact installed revision is stored. If missing or questionable, investigate only on user request.
- Do not publish or send changes without a user request.

### Resolution Points

- ❓ **Contribution workflow**
  - **Resolution:** Pending
  - **Details:** Define how to prepare and review a change against its source without a recorded revision, and handle missing, read-only, or unavailable upstream repositories.

## Q5: Cross-platform skill validation

### Question

How should the new installation and management workflows be verified across supported operating systems and clients?

### Why It Matters

Linux/macOS symlinks and Windows junctions or file links behave differently; migration, removal, and updates must preserve a consistent global skill set.

### Context

Follow-up to [multi-source skill management](decisions/20261002-1759-multi-source-skill-management.md), [one-time skills reset migration](decisions/20261002-1831-one-time-skills-reset-migration.md), [URL-only skill source registry](decisions/20261002-2026-url-only-skill-source-registry.md), [skill source safety review](decisions/20261002-2058-skill-source-safety-review.md), and [trusted Agent Hub core installation](decisions/20261002-2152-trusted-agent-hub-core-installation.md).

### Constraints

- Cover Factory Droid, Devin CLI, and Claude Code, with a path for future compatible clients.
- Preserve unrelated user-owned data and settings; legacy skill contents are kept only in the two-backup rotation.

### Resolution Points

- ❓ **Test matrix**
  - **Resolution:** Pending
  - **Details:** Define supported platform/client combinations and no-prompt trusted core setup, unattended legacy reset, repeat-install no-op, URL-only registry persistence, root `skills/` discovery, source-less skill updates, source URL restrictions, unsafe/incomplete skill reviews, behavioral explanations, separate approvals for non-core changes, managed updates, collision, backup restoration, link reconstruction, and oldest-backup pruning scenarios.

### Findings

1. Before the trusted-core exception, twelve temporary offline Linux installer checks passed (fresh approval, legacy reset, backup retention, archive link rejection, source seeding, and rollback). The test file was removed at the user's request.
2. macOS and Windows runtime validation remains open; PowerShell is unavailable in the current environment.
3. Skill-only browsing, installation, updates, removal, and behavioral safety review remain unverified.
4. After the trusted-core exception, a temporary offline Linux check passed for no-prompt fresh setup, hardcoded URL despite an override variable, and repeat-install no-op.
5. A live Linux migration using the published installer succeeded; the old `synced/` content was verified in the backup. After trimming the release to instructions and a shared-skills link, temporary offline Linux fresh and legacy setup checks passed. The live release was cleaned without changing the shared skills folder.
6. After removing the versioned release layout, temporary offline Linux checks passed for fresh setup, legacy migration, and already-managed migration to direct `AGENTS.md` links. Windows and macOS runtime behavior remains unverified.
7. Temporary Linux checks passed for ownership-marker retirement after fresh and migrated setup, cleanup of an already-complete layout, preservation of modified ownership files, and retention on a failed migration. The completed live layout's unmodified legacy marker was removed.

### OS Owner TODOs

Following the [canonical executable decision](decisions/20261115-2209-canonical-integration-executables.md), Ubuntu work can proceed independently. Maxim Nikitin uses Ubuntu and is not responsible for performing unavailable Windows or macOS checks.

1. **TODO: Windows integration commands and native validation.**
   1. **Owner:** Windows owner, not assigned.
   2. **Work:** Pick up the executable/PATH contract on Windows, investigate the native entry-point and activation design where necessary, obtain approval for platform choices, implement approved changes, and run native validation for supported clients.
   3. **Evidence required:** Intended-command lookup without aliases, fresh non-interactive and child-process use, argument forwarding and spaces, repeat installation, existing-provider/native-name collisions, preservation, and rollback. Record the Windows version, shell/client, commands, outputs, and remaining limitations.
   4. **Readiness:** Native environment, owner, and platform-specific design are missing. This is an owner TODO, not an approved design or ready executable task.
2. **TODO: macOS integration commands and native validation.**
   1. **Owner:** macOS owner, not assigned.
   2. **Work:** Pick up the executable/PATH contract on macOS, confirm supported shell activation, resolve native-name conflicts such as the unrelated macOS `say`, obtain approval for platform choices, implement approved changes, and run native validation for supported clients.
   3. **Evidence required:** Intended-command lookup without aliases, fresh non-interactive and child-process use, argument forwarding and spaces, repeat installation, collisions, preservation, and rollback. Record the macOS version, shell/client, commands, outputs, and remaining limitations; do not infer support for Say's Ubuntu/ALSA implementation.
   4. **Readiness:** Native environment, owner, and any required platform-specific design are missing. This is an owner TODO, not completed support or a ready executable task.

## Q11: Devin CLI configuration path on Windows

### Question

Does `install.ps1` link Devin CLI's skills and instructions where Devin reads them on Windows?

### Why It Matters

`install.ps1` uses `%USERPROFILE%\.config\devin` unless `DEVIN_CONFIG_HOME` is set. Devin's hook documentation names `%APPDATA%\devin\config.json` as the Windows user config. If Devin reads skills and `AGENTS.md` from `%APPDATA%\devin` too, Windows Devin users get no Agent Hub skills or instructions.

### Context

Found by the Devin CLI validator during the Say input guard work on 2026-12-13, from Devin's documentation; it has not been observed on Windows. The Say guard installer follows Devin's documented `%APPDATA%\devin` for hooks on Windows.

### Resolution Points

- ❓ **Windows Devin paths** (Windows owner, Devin CLI validator)
  - **Resolution:** Pending
  - **Details:** Confirm on Windows where Devin reads skills, `AGENTS.md`, and hooks, then align `install.ps1`. Blocked until a Windows owner is assigned.
