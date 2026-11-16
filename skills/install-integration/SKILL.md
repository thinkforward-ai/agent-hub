---
name: install-integration
description: Discover or install integrations, configure optional shell aliases, guide the user until the integration works, and map project capabilities.
source: https://github.com/thinkforward-ai/agent-hub
metadata:
  resources:
    - scripts/bootstrap.sh
---

# Install an Integration

1. Read the tool skill's `metadata.integration` and additional instructions.
   Require dependency and resource arrays; use `[]` when empty. All source
   resources belong in metadata. For native tooling, `command` names an OS
   executable. For bundled tooling, it identifies an executable resource
   relative to the resource root.

2. For discovery, inspect metadata, command locations, and files without
   invoking integration commands. Report detected installation separately
   from user-confirmed readiness. Do not install, download, authenticate,
   activate shell configuration, or change preferences during discovery.
   Do not maintain a separate installed-tool inventory.

3. Before installation changes, describe the complete plan: dependencies
   to reuse or install, sources, commands, privileges, affected files,
   alias selections, project mappings, activation, verification,
   and rollback limits. Use only trusted read-only inspection beforehand.

4. Highlight any major or critical security risks, including their cause,
   possible impact, and available mitigation. Disclose material uncertainties.
   If none are identified, say so without claiming the installation is
   risk-free.

5. After the preview and risk disclosure, ask with exactly two options:
   `Allow` and `Reject`. Proceed only after explicit `Allow`. Rejection,
   cancellation, or no answer means no installation changes. Material
   changes to the plan or risks require another preview and approval.

6. Installing an integration includes installing its agent-facing skills and
   supporting resources into Agent Hub's shared skills folder, alongside its
   tooling. Include named skill additions or updates in the installation plan
   and approval, following existing skill-review, naming, backup, and update
   rules. Reuse suitable installed skills and tooling; do not reinstall
   working tools merely to add missing skills. Installation is complete only
   when the required skills are installed and tooling verification passes.
   Report partial installation explicitly.

7. Reuse suitable native dependencies or follow the approved OS installation
   process. When privileged installation is needed and `sudo` cannot prompt,
   use `pkexec` in a local active graphical session so the user approves in
   the desktop password dialog; otherwise give the user the command to run.
   Keep OS-managed tools in their normal locations. Install custom
   resources under `${AGENT_HUB_HOME:-$HOME/.agent-hub}/tools/<id>/`,
   preserving relative paths. For bundled tooling, require an integration
   ID matching `[a-z0-9][a-z0-9-]*` and an executable declared resource
   whose resolved path stays inside `tools/<id>/`. Expose it as
   `bin/<id>` in Hub home using a symlink; verify any required interpreter.
   Reuse matching managed links; stop on unmanaged or other-provider
   command, alias, or function collisions. Preserve selected aliases and
   defaults, but do not require aliases for canonical command lookup.
   Do not create duplicate wrappers or an installed-tool inventory.
   Implementation languages are unrestricted. Preserve existing files;
   stop on unmanaged collisions and retain prior managed content for recovery.
   Do not introduce `.local`/`.config` storage or edit shell startup files;
   Agent Hub's installer owns the marked Bash login-profile PATH block and
   `~/.bashrc` bootstrap hook.

8. Deploy this skill's declared bootstrap resource as `bootstrap.sh` in
   Agent Hub home when it is missing or outdated. Preserve unrelated content and disclose
   updates in the installation plan.

9. Optional `metadata.integration.aliases` declares shell alias names and
   default argument arrays. Store selected bindings in Hub's `aliases.sh`.
   Bind unclaimed names; preserve existing selections when another provider
   is installed. Do not silently shadow unmanaged names. Quote executable
   paths and default arguments safely; never evaluate metadata as shell code.
   No declared aliases means no alias configuration.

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

11. Guide the installation until the integration works. After installation,
    run the integration's declared verification yourself and report its
    output against the expected result.
    Run declared checks through the canonical executable, not an alias.
    Verify its intended target with aliases disabled and in fresh
    non-interactive and child-process shells after explicit initialization.
    Report OS-specific checks actually run; leave other-platform
    validation as TODOs for the corresponding OS owners.
    Fall back to one user-run step at a
    time, with its expected result, only for steps the agent cannot perform,
    such as privileged installation, microphone or other interactive input,
    or activation in the user's own shell.
    Give the user the canonical command and any selected optional aliases
    for use outside the agent. On failure, diagnose and propose the
    next step; changes beyond the approved plan need a new preview and
    approval. Finish when verification passes; if it could not run, report
    readiness as unverified.

12. When project mapping is requested, identify the project, capability,
    chosen integrations, and purpose. Ask only for missing information.
    Record the approved mapping in the project's `capabilities.md`.
    Preserve unrelated mappings and omit machine-specific installation state.
    Capability mapping does not automatically create an alias.

13. On failure, restore prior managed content where safe and report changes
    that cannot safely be reversed. Do not automatically uninstall OS packages.
    Report installation status, alias selections, activation instructions,
    project mappings, verification results, and any user fallback steps.
    Installation approval covers the declared verification, not later
    consequential tool use.
