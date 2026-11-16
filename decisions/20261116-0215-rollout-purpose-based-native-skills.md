# Reviewed rollout of purpose-based references to ThinkForward-native skills

**Accepted by:** Maxim Nikitin (project manager)
**Date:** 2026-11-16

## Problem Description

1. Q9 established a purpose-based cross-capability reference rule in the
   [authoring decision](20261116-0143-purpose-based-cross-skill-references.md),
   without automatically migrating existing skills.
2. The user requested cleanup of existing instructions, publication, and
   local reinstallation, and explicitly limited the work to
   ThinkForward-native skills, excluding third-party/service-synced skills.
3. Review covered fourteen native skills and their four supporting resources
   from Agent Hub, Project Guide, Integrations, and Business Lab.
   Eight source skills needed edits: two Agent Hub skills and six Project
   Guide lifecycle skills. Other native source skills already conformed.
4. Source and installed bodies differed beforehand in three Project Guide
   skills: project startup, project-work coordination, and terminology.
   Their source versions contain the already-approved milestone demo and
   explicit stakeholder-confirmation guidance. The reinstall preview
   explicitly included these differences.
5. Project Guide's Framework guardian reviewed its changes within that
   project's authority: no objection, with phase gates, optional
   terminology, central definitions, and milestone safeguards preserved.
6. The exact source and installed diffs, file scope, two-repository push,
   backups, staged activation, rollback limits, and the three existing
   source-version differences were presented together. The user explicitly
   approved that batch before any source or installed skill edits.

## Decision

1. Apply the reviewed purpose/trigger replacements to native skill
   handoffs, resource requests, and the generated learning callback.
   Remove the unnecessary concrete foreign-skill naming example.
2. Keep provider-owned resource links, operational command names, metadata,
   installation names, provenance, project artifact paths, and all other
   source instructions unchanged.
3. Publish the approved source edits in Agent Hub and Project Guide.
   The user request and Project Guide's own review authorize its local
   edits; Agent Hub roles do not impose decisions on another project.
4. Reinstall all fourteen native skills from the reviewed local source
   snapshots after publication, including the three disclosed Project Guide
   milestone-guidance updates. This is not an unreviewed upstream refresh.
5. Stage and verify all eighteen managed files, retain verified recovery
   copies, and stop for unsafe paths or concurrent changes. Preserve
   unknown extra files and all third-party/service-synced skills.
6. Do not change tool payloads, models, dependencies, aliases, startup
   configuration, credentials, or unrelated project work. Record no audio.

## Explanation

1. This is an explicitly approved rollout, not automatic migration under
   the original authoring rule. The earlier decision remains immutable;
   its non-rollout boundary is extended only for this reviewed native batch.
2. Runtime discovery can select a suitable capability from its description
   without embedding another provider's skill name or resource path.
3. Reinstallation must disclose complete installed deltas, not hide
   existing source-version changes behind a small reference cleanup.
4. Description matching still requires judgement. Review and parity checks
   do not prove model behavior or certify perfect safety.

## Consequences

1. Execute and validate the exact approved source replacements, then commit
   and push only the two affected repositories with configured identities.
2. Preserve Integrations' issue-register work and Business Lab's untracked
   IDE directory; no publication from those repositories is requested.
3. Reinstall the fourteen native skills with the existing name-prefix and
   provenance transformations and approved permissions, then verify all
   eighteen files and shared client links.
4. Retain installation backups and completion evidence. Remove temporary
   review and staging resources after their results are recorded.
5. No roadmap milestone or cross-platform support is adopted or claimed.
