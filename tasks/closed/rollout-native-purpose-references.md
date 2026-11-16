# Roll out native purpose-based references and reinstall skills

**Decision:** [Reviewed ThinkForward-native rollout](../../decisions/20261116-0215-rollout-purpose-based-native-skills.md).

## What

Apply the exact approved reference cleanup to eight native source skills,
publish Agent Hub and Project Guide, and reinstall all fourteen reviewed
ThinkForward-native skills and their four resources locally.

## Why

Apply Q9 to existing native instructions without modifying third-party
skills or hiding unrelated installed-version changes.

## How

1. Verify the approved source and installed baselines before writes. The
   reviewed manifest SHA256 is
   `9b773b8b72012367ce1b5d3c4fa3f3778e5c55b0925c8d2acb096e3e793f207b`.
   Stop on concurrent changes or unsafe paths. Preserve metadata and
   source permissions.
2. Apply only these exact replacements to the named source skills:

   1. **role-visibility** in `project-guide/skills/start-project/SKILL.md`, `project-guide/skills/refine/SKILL.md`, `project-guide/skills/decide/SKILL.md`, `project-guide/skills/raise-issue/SKILL.md`, `project-guide/skills/work-on-project/SKILL.md`, `project-guide/skills/complete-task/SKILL.md`:

      Replace:

      ```text
      For visible role involvement, follow the **Role visibility** convention
      in the Project Guide glossary skill when available. Its absence does
      not block this phase.
      ```

      With:

      ```text
      For visible role involvement, use an available project-terminology
      capability to find the **Role visibility** convention through its own
      instructions. Its absence does not block this phase.
      ```

   1. **starter-role-resource** in `project-guide/skills/start-project/SKILL.md`:

      Replace:

      ```text
         roles from the starter role catalogue (`roles-catalogue.md` in the
         Project Guide glossary skill) that the idea evidently needs, adapted to
         the project. For needed expertise
      ```

      With:

      ```text
         roles the idea evidently needs from an available starter role catalogue,
         adapted to the project. Identify a matching provider by description and
         follow its instructions to locate the catalogue. For needed expertise
      ```

   1. **optional-terminology** in `project-guide/skills/work-on-project/SKILL.md`:

      Replace:

      ```text
      If no project exists and a new goal was supplied, bootstrap it. When an
      optional Project Guide glossary skill is installed, read its main terms and
      check them internally before starting or resuming. Its absence does not
      block progress or require a user-facing recitation.
      ```

      With:

      ```text
      If no project exists and a new goal was supplied, bootstrap it. When an
      available capability provides project terminology, read its definitions
      and check them internally before starting or resuming. Its absence does
      not block progress or require a user-facing recitation.
      ```

   1. **task-completion-handoff** in `project-guide/skills/work-on-project/SKILL.md`:

      Replace:

      ```text
         task** when one looks finished (through `complete-task`; never move
         tasks here),
      ```

      With:

      ```text
         task** when one looks finished (through an available task-completion
         capability; never move tasks here),
      ```

   1. **completion-trigger** in `project-guide/skills/complete-task/SKILL.md`:

      Replace:

      ```text
      Someone reports a task done, or chooses **complete a task** in
      `work-on-project`.
      ```

      With:

      ```text
      Someone reports a task done, or chooses **complete a task** while
      coordinating project work.
      ```

   1. **milestone-progress-provider** in `project-guide/skills/complete-task/SKILL.md`:

      Replace:

      ```text
         3. Add the roadmap progress entry and mark satisfied milestone
            criteria `✅`, as `work-on-project` describes.
      ```

      With:

      ```text
         3. Add the roadmap progress entry and mark satisfied milestone
            criteria `✅`, following the milestone-progress rules from an
            available project-work coordination capability.
      ```

   1. **completion-transition** in `project-guide/skills/complete-task/SKILL.md`:

      Replace:

      ```text
      Next: complete another finished task, register a follow-up issue through
      `raise-issue`, or return to `work-on-project`.
      ```

      With:

      ```text
      Next: complete another finished task, use an available issue-registration
      capability for a follow-up, or return to an available project-work
      coordination capability.
      ```

   1. **proposal-format-provider** in `project-guide/skills/decide/SKILL.md`:

      Replace:

      ```text
      1. Compare every proposal, in full and in the refine Proposal Format,
         against the issue's constraints, evidence, risks, and dissent,
      ```

      With:

      ```text
      1. Compare every proposal, in full and in the proposal format supplied by
         the issue-refinement capability, against the issue's constraints,
         evidence, risks, and dissent,
      ```

   1. **learning-template-callback** in `agent-hub/skills/integrate-learnings/SKILL.md`:

      Replace:

      ```text
      invoke `integrate-learnings`.
      ```

      With:

      ```text
      invoke an available capability for reviewing and integrating reusable learnings.
      ```

   1. **remove-concrete-management-example** in `agent-hub/skills/manage-skills/SKILL.md`:

      Replace:

      ```text
       (for example, `project-guide-open-question`)
      ```

      With:

      ```text

      ```

3. Validate all remaining source text and frontmatter against the baseline,
   scan for foreign-name/path handoffs, retain own-provider resource links,
   and run scoped whitespace, Bash syntax, and installer regression checks.
4. Publish only the approved Agent Hub and Project Guide source changes and
   their project records. Review staged diffs and identities; never stage
   temporary files, Integrations' issue register, or Business Lab's IDE
   directory. Do not force-push or bypass hooks.
5. After publication, stage and verify the eighteen reviewed files under
   the fourteen native installed folders. Preserve the standard installed
   prefixes and provenance notes. Include the explicitly reviewed existing
   Project Guide milestone updates in startup, coordination, and glossary.
6. Back up existing files and verify those backups before activation.
   Update only reviewed managed files, preserve unknown extras, use
   directory mode `0755` and instruction mode `0644`, and preserve reviewed
   supporting-file permissions. Refuse unsafe paths and concurrent changes.
7. Test staging, repeat no-op, rollback after partial and complete writes,
   and refusal of unexpected changes before live activation. If activation
   fails, restore only this batch's unchanged writes and report conflicts
   with backup locations rather than overwriting concurrent work.
8. Verify all fourteen skills and four resources against reviewed source,
   check all three client links, and demonstrate provider-led resource
   lookup. Do not run audio capture, install tools, download models, edit
   aliases/startup files, or modify service-synced skills.
9. Record publication and reinstall results, close the task, publish its
   completion record, and remove only this batch's temporary resources.

## Acceptance criteria

1. Exactly eight native source instruction files receive the approved
   replacements; metadata, own-provider resources, source permissions,
   and all unrelated instructions remain unchanged.
2. Source checks pass and Agent Hub and Project Guide source updates are
   committed and pushed with matching local/remote references.
3. All fourteen native skills and four supporting resources match the
   reviewed source forms after only standard installation transformations.
   The three previously disclosed milestone-guidance differences are
   included; all three client links remain intact.
4. Verified backups exist. Staging, repeat no-op, rollback after 1, 9, and
   18 writes, concurrent-change refusal, symlink refusal, and unrelated-data
   preservation checks pass.
5. Real provider-owned resource lookup, Bash syntax, scoped formatting, and
   all seventeen existing installer regression tests pass. Report the
   distinction between policy review and model-behavior evaluation.
6. Third-party skills, integration tool payloads, models, aliases, startup
   files, and unrelated repository work remain untouched. Retain backups,
   remove temporary review/staging files, and record honest limits.

## Prerequisites

1. The user explicitly approved the exact native-only source/installed
   batch, both source publications, and the backed-up local reinstall.
2. Project Guide's Framework guardian gave no objection.
3. All eighteen source and eighteen installed files matched the reviewed
   pre-edit snapshot. All supporting resources were reviewed without
   execution; safe restoration references and existing client links exist.

## Dependencies

None.

## Validation evidence

**Date:** 2026-11-16

1. **Source scope:** All eight source instruction changes matched the exact
   approved replacements. All eighteen reviewed source files, frontmatter,
   source permissions, and own-provider resources matched their expected
   forms after publication.
2. **Publication:** Source updates were pushed and matching local/remote
   references verified for
   [Agent Hub dbf8ea9](https://github.com/thinkforward-ai/agent-hub/commit/dbf8ea9fadc967e369c47b4db03b2c18cc406cb2)
   and
   [Project Guide 261ff4d](https://github.com/thinkforward-ai/project-guide/commit/261ff4d110c73c29616cd21524f35bb9e170469a).
   The source-only Project Guide task is closed in its own repository.
3. **Reinstallation:** Fourteen native skills and four supporting resources
   were staged, backed up, and activated. All eighteen installed files
   matched the reviewed source forms after standard name/provenance
   transformations. The three disclosed milestone-guidance updates are
   included. Instruction modes are `0644`, native directories are `0755`,
   and supporting-file permissions match reviewed source.
4. **Recovery:** All eighteen original files and their modes were verified
   in `~/.agent-hub/backups/native-skills-20261116-022751-l50y5t85/`,
   with a recovery manifest. Backups are retained.
5. **Safety checks:** Seven final fixture cases passed: successful install,
   repeat no-op, rollback after 1/9/18 writes, concurrent-edit refusal, and
   symlink refusal, with extra user files, a vendor skill, aliases, tools,
   and startup data preserved. The first fixture attempt stopped because
   its implicit directory mode differed under the environment's umask;
   fixture modes were made explicit without relaxing live validation.
   No live instruction files changed until all safety cases passed.
6. **Live checks:** A second live install was a no-op without new backups
   or rewrites. All 42 native instruction paths across Factory Droid,
   Devin CLI, and Claude Code resolved to the correct shared files.
   A terminology provider was selected from its description and its own
   declared catalogue link was followed successfully.
7. **Regression and formatting:** All seventeen installer regressions
   passed in 1.105 seconds. Bash syntax, exact-content, metadata, foreign
   reference, and scoped whitespace checks passed. Broad repository checks
   reported unrelated EOF warnings in concurrent issue-register edits in
   Agent Hub and Project Guide; those files were not modified or staged.
8. **Boundaries:** Live writes were limited to the reviewed native files,
   recovery copies, and temporary staging. Service-synced skills, tool
   payloads, models, aliases, startup files, and unrelated repository work
   were excluded. No audio capture, model/package downloads, or privilege
   changes occurred.
9. **Limits:** Source and policy checks are not automated model-behavior
   evaluation. No roadmap milestone or native Windows/macOS support is
   claimed. Temporary review resources are removed after this evidence
   is recorded; recovery copies are not temporary resources.

## Completion

**Date:** 2026-11-16
**Confirmed by:** AI (Installer maintainer, delegated)

1. **Approved source scope met:** The skill maintainer verified exactly
   eight approved native instruction edits, with metadata, own-resource
   links, source modes, and unrelated instructions preserved.
2. **Source publication met:** Both source commits linked above are
   published with matching local/remote references and passing scoped
   checks. Unrelated issue-register edits were excluded.
3. **Native installation met:** Fourteen native skills and four resources
   match the reviewed forms, including all three disclosed existing
   milestone-guidance differences; 42 client paths resolve correctly.
4. **Recovery and refusal checks met:** All eighteen backup contents and
   modes were verified. Seven safety cases and the live repeat no-op
   passed without overwriting concurrent or extra data.
5. **Lookup and regression checks met:** Provider-led resource lookup,
   Bash syntax, scoped formatting, and seventeen installer regressions
   passed. Source review is not model-behavior evaluation.
6. **Preservation and cleanup met:** Third-party skills and protected
   configuration/tooling were excluded from writes, recovery copies
   remain, and this batch's three review files and empty scratch directory
   were removed after recording evidence. There is no roadmap to update;
   no milestone or untested platform support is claimed.
