# Purpose-based cross-skill references and provider-led discovery

**Decided by:** AI (Skill maintainer, delegated)
**Date:** 2026-11-16

## Problem Description

1. Q9 asked whether skill-authoring guidance should require references to
   other skills, integrations, and their resources by purpose or trigger
   instead of identifiers. The originating reviewed opinion reported a
   cross-skill glossary path breaking after installation-name prefixing.
2. The existing creation skill already required trigger-based handoffs,
   but did not cover integrations, requests for another provider's
   resources, or how to discover that provider and its resources.
3. Source and installed guidance matched after the documented name and
   provenance transformations. The management workflow preserves source
   bodies and does not rewrite arbitrary cross-skill instructions.
4. Reading the installed terminology provider's instructions and following
   its own resource link successfully located its role catalogue. Callers
   need not assume another skill's installed name or sibling directory.
5. One refined proposal was reviewed: purpose-based references with
   provider-led discovery. It avoids name and layout dependencies without
   adding a registry or resolver. Its costs are matching descriptions and
   reading provider instructions; it cannot supply a missing provider or
   automatically migrate existing callers.
6. Skill maintainer (AI) had no concern. Installer maintainer (AI) required
   retaining installation naming and provider-owned internal resource
   links. Safety and validation reviewer (AI) required reporting missing
   providers without guessing and retaining review and action approvals.
   The proposal incorporates all conditions; no dissent was recorded.
7. The Skill maintainer selected this proposal within the recorded
   delegation. Maxim Nikitin separately approved the exact source and
   shared installed skill replacement before implementation.

## Decision

1. In authored instructions, refer to other skills, integrations, and
   their resources by purpose or trigger, never by skill name, filename,
   or path.
2. Match the need to available capability descriptions, then read the
   selected provider's instructions to locate its resources. If no suitable
   provider can be identified, report the gap instead of guessing.
3. Replace only the creation skill's final paragraph with the exact
   approved wording, in source and its shared installed copy. Preserve
   metadata, naming, provenance, permissions, and all other instructions.
4. This is a cross-capability reference rule, not a ban on a provider's
   own internal resource links or the runtime identifiers required to
   invoke a capability discovered from its description.
5. Do not introduce a resolver, registry, guessed fallback paths, install
   renaming, automatic body rewriting, or bulk migration of existing
   skills. Other repositories remain under their own authority.
6. Discovery and installation do not waive source review or use-time
   approvals. This approval authorizes no recording, tool installation,
   commit, push, or external sharing.

## Explanation

1. Purpose and trigger describe the needed behavior independently of who
   supplies it. The selected provider owns its internal resource layout.
2. A caller can request a role catalogue or voice-input capability without
   hardcoding the provider's skill name or resource path. Concrete lookup
   follows discovery; it is not another authored dependency.
3. Existing installation prefixes and provenance remain useful for
   management and do not need to leak into handoff instructions.
4. Provider descriptions and instructions remain necessary. This rule
   improves portability but does not guarantee discovery when a capability
   is missing or its description is insufficient.

## Consequences

1. Apply and validate the approved creation-skill update in source and
   the shared installed copy, using the tracked original and deterministic
   installation transformations as the recovery reference.
2. Remove resolved Q9 from the issue register without reusing its ID.
   Preserve Q4, Q5, the next-ID counter, and accepted historical decisions.
3. Link this rule from current project understanding. Record exact-edit,
   parity, resource-discovery, and preservation evidence in its task.
4. Apply the authoring rule to future skill creation and revision.
   Existing providers are not claimed migrated. No roadmap milestone
   or cross-project change is created by this decision.
