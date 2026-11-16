# Apply purpose-based cross-skill authoring guidance

**Decision:** [Purpose-based cross-skill references and provider-led discovery](../../decisions/20261116-0143-purpose-based-cross-skill-references.md).

## What

Update the creation skill in source and its shared installed copy with the
exact approved cross-capability reference and resource-discovery rule.

## Why

Resolve Q9's gap without hardcoding another provider's identity or layout,
while retaining the existing installation and approval contracts.

## How

1. Verify the source and installed copy still match after documented name
   and provenance transformations. Retain the tracked source baseline
   and deterministic installed form for recovery. Stop on unexplained
   differences or concurrent edits.
2. Replace the final paragraph in `skills/create-skill/SKILL.md`:

   ```text
   Hand off to another skill by stating its trigger (the situation or need that starts it), not by naming it.
   ```

   with:

   ```text
   Refer to other skills, integrations, and their resources by purpose or trigger
   (the situation or need that starts it), never by skill name, filename, or path.
   Match the need to available descriptions, then read the selected provider's
   instructions to locate its resources. If no suitable provider can be
   identified, report the gap instead of guessing.
   ```

3. Verify that exact source replacement before applying the same change to
   `~/.agent-hub/skills/agent-hub-create-skill/SKILL.md`. Preserve its installed
   name, provenance note, and mode. Verify parity after installation.
   If verification fails, restore only this change from the verified
   baseline; stop instead of overwriting concurrent work.
4. Review representative handoffs against the rule: alternate provider
   names, installation prefixing, another provider's resource, own internal
   resources, and no suitable provider. Exercise resource discovery through
   a real installed provider's instructions and its own declared link.
   Do not invent a matching implementation or claim model-based evaluation.
5. Remove only resolved Q9 from the issue register; preserve Q4, Q5, and
   next ID Q10. Link the decision from the overview. Keep older decisions
   and other repositories unchanged.
6. Check exact edits, source/installed parity, client link targets,
   metadata, modes, whitespace, and record links. Run the existing 17
   installer regression tests and Bash syntax check as regression checks.
7. Do not rewrite other skills, install tools, record audio, change startup
   files, commit, or push.

## Acceptance criteria

1. Source differs from its verified pre-edit baseline only by the exact
   approved final-paragraph replacement; metadata and other instructions
   are unchanged.
2. Installed guidance matches source after only documented name and
   provenance transformations. Permissions and the three existing client
   links remain intact.
3. Case review covers purpose-based skill/integration references, resource
   discovery, prefix independence, own-provider internal links, and honest
   missing-provider handling. A real installed provider's declared resource
   is located successfully without guessing a sibling skill path.
4. Q9 is captured by the immutable decision and removed from the unresolved
   register. Q4, Q5, and next ID Q10 are unchanged; the overview links to
   the decision; task and decision links resolve.
5. All 17 installer regression tests, Bash syntax, and scoped whitespace
   checks pass. No unrelated skill, installer, startup, tool, other-project,
   or external changes occur.

## Prerequisites

1. The reviewed proposal includes all three technical role verdicts.
2. The Skill maintainer selected the proposal within delegation, and the
   user explicitly approved the exact source/shared skill update.
3. Source, installed guidance, and their documented transformations are
   available and were checked before editing.
4. Existing client links and the installed terminology provider are
   available for read-only validation.

## Dependencies

None.

## Completion

**Date:** 2026-11-16
**Confirmed by:** AI (Skill maintainer, delegated)

1. **Exact approved edit, met:** Compared the complete source against its
   tracked pre-edit baseline after only the approved final-paragraph
   replacement. The result matched exactly; frontmatter and all other
   instructions are unchanged. Source was validated before the installed
   copy was updated.
2. **Shared installation, met:** Before updating, installed guidance
   matched the original deterministic installed form. After updating,
   it matched the new source byte-for-byte after only the name-prefix
   and provenance-note transformations. Source and installed modes remain
   `0644`. Factory Droid, Devin CLI, and Claude Code skill paths all
   resolve to the updated shared file.
3. **Reference and discovery review, met:** Reviewed purpose-based handoffs
   with alternate provider names, installation prefixing, another
   provider's resources, provider-owned internal links, and no suitable
   provider. Read the installed terminology provider's instructions and
   followed its declared role-catalogue link successfully, without
   assuming a sibling skill folder. The wording requires reporting a gap
   instead of guessing. This is policy case review plus a real resource
   lookup, not automated model-behavior evaluation.
4. **Resolution and records, met:** The accepted decision captures Q9,
   its evidence, the reviewed proposal, all three technical role verdicts,
   and separate exact-edit approval. Q9 was removed. The remaining issue
   register is byte-identical to the prior tracked Q4/Q5 register, including
   next ID Q10. The overview and task link to the new decision.
5. **Validation and scope, met:** All 17 existing installer regression
   tests passed in 0.984 seconds, `bash -n bin/install.sh` passed, and
   tracked-diff plus explicit new-record whitespace checks passed.
   Post-test status confirmed fixture cleanup and only the approved
   source guidance and project records changed. Other skills, installer
   code, startup files, tools, and other repositories were not changed.
   No audio recording, commit, push, or external sharing occurred.
6. **Milestones and limits:** No roadmap milestones are defined, so none
   is claimed achieved. Existing skills are not claimed migrated;
   the rule applies when authoring or revising them. Records remain local.
