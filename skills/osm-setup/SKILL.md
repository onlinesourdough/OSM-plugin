---
name: osm-setup
description: "Set up or resume OSM and its Notion context home, repair a broken install, or interview the user when goals are unclear or they want to think it through first."
metadata:
  version: "4.2.0"
---

# OSM:setup

Conduct onboarding from a connected Notion workspace to a verified home and a
useful first task. Reuse answers; resume at the next gap. Explain the useful
result before unfamiliar questions; use [Setup](references/setup.md) for the welcome. Use the conversation's
language; on a neutral resume, use its recorded preference or working content,
not the fixed English title, to choose the language.

Track the accepted plan: known answers, verified work, open choices/proof gaps
and next action. Use native progress or one task-evidence checklist; Codex follows
[tracking](references/codex-tracking-acceptance.md). Reuse state and dated proof on resume.
Before handback, check [acceptance](references/setup.md#acceptance-and-continuity):
continue authorised work or ask the next material question. A completed subtask
does not complete Setup. Creating a goal requires authority.

Codex **Set up**, the **OSM:setup** skill picker entry, or a request naming OSM
starts this skill. Bare `/setup` can select another plugin; do not claim that
generic command is OSM's entry or that ordinary Notion setup needs an API key.
Reuse accepted setup and connections; verify access, not badges or links. For
package installation or a requested bridge-only change, use the
[adapter route](references/adapters.md). Installation alone creates no home and
needs no global instruction edit. Use the [Notion access](references/panel.md) procedure for Codex connection checks.
Use the [procedure index](../osm/index.md) for earlier names and package recovery.

Loop: Setup builds or repairs the home, Prime and Log open and close each
task, Dreaming tends it between tasks and Council checks results; gaps return
here. Asked to interview or think first, or when unclear goals change the next
action, use the [interview](references/interview.md); it installs nothing.

## One path

Setup leads Data & Context, Manage Data & Context and Skill Creator; nothing
calls back into Setup:

1. **Connection and access.** Inspect exposed connections first and reuse a
   working connection or recorded choice. For new ordinary setup, check the
   official Notion plugin and connection; install through the supported host
   route when authorised, guide sign-in and verify the workspace with a scoped
   safe read. Use a
   dedicated connection when the selected team, worker or unattended workflow
   needs its own identity or access scope.
   Unavailable or declined access stays an explicit gap while other work
   continues. If the selected route requires a credential or rotation, use
   [credential setup and verification](references/credentials.md).
   No secrets in chat or context.
2. **Understand the business.** Use the [business coverage check](references/business-context.md)
   for goals, offers, customers, positioning and systems, reusing what the
   workspace already shows. [Interview](references/interview.md) only where
   material context is missing, with its
   [owner-context guide](references/owner-context.md); never a
   fixed questionnaire.
3. **Map sources, artifacts and authority.** The definition is the gateway:
   record each source's purpose, scope, actual account/reader, permitted
   actions, processing environment and retention. Keep operational originals
   and heavy media at their owner; Notion keeps non-granting references, never
   credentials. Normally query an AI-native source directly, reusing its
   connection. Files and repositories are sources/artifacts, not homes. Locate
   a named task-relevant source before substituting a generic result;
   [setup](references/setup.md) owns the minimal follow-up and source agreement.
4. **Reuse or create.** [Data & Context](../osm-data-context/index.md) engineers
   the home, definition and core Knowledge, Memory and Skills roles. Reuse actual
   IDs, create only missing stores, and replay without duplicates. Include the
   [Content foundation](../osm-data-context/references/notion/content-foundation.md)
   in a new home's short plan: reuse an existing Notion or authoritative external route,
   record a deferral, or propose one empty store. Personal Content methods stay
   optional. No retrofit on normal resume. Discover actual store types/metadata
   before mapping; follow the architecture's
   [record lifecycle](../osm-data-context/references/architecture.md#record-lifecycle).
   Before building, explain the foundation/adoption plan and open choices,
   reusing answers. New roots use **AI Operating Model** untranslated and the
   [root template](../osm-data-context/assets/data-and-context-root.md) for the
   definition and existing public-guide icons. Start the body with the definition,
   then native databases; existing roots follow the owner's request/write policy.
5. **Adopt.** Record the owner's write policy once (a new root's definition
   `write_policy`): whole-home proposed, never assumed. Save the thin pointer in
   the host's persistent instruction file, or built-in standing
   memory/instructions if it has no file.
   Instantiate the [bridge](../osm-data-context/assets/bridge.md)
   with the verified root; check its shared lines and refer to policy, never
   copy it. Keep its conditional Prime line for ordinary chats: Prime excludes
   independent work before reading Notion. Place the pointer at the authorised
   scope; preserve unrelated instructions and selected accounts/dedicated routes.
6. **Optional upkeep.** [Manage Data & Context](../osm-manage-data-context/index.md)
   owns manual/task-time curation; [Dreaming](../osm-dreaming/SKILL.md) reflects
   across recent work. Scheduling through the host needs an explicit request
   and exact authority. Record only readable history/source routes; unavailable
   or unqualified routes stay explicit gaps. For recurring upkeep, create one
   daily Dreaming routine in the runner whose prompt carries Dreaming's
   [run rules](../osm-dreaming/SKILL.md#run-rules) and no-report return. The
   definition records only its
   [setup block](../osm-dreaming/references/coverage.md#host-setup) and that
   [run receipts](../osm-data-context/references/architecture.md#maintenance-loop)
   stay in the runner's history, not Notion.
7. **Check the whole accepted plan.** Deliver the agreed result and verify the
   foundation, continuing write policy, pointer and brief snapshot confirmation.
   An explicitly chosen narrow policy is valid; a task grant alone does not
   settle future writes. Continue remaining authorised work or ask one concrete
   unresolved choice. Honour a pause, decline or capability limit with its exact
   remaining state and next action. Check relevant [setup scenarios](references/setup-scenarios.md);
   report unavailable proof. Unchanged resumes need only their task checks.

Use [setup](references/setup.md) for readiness and acceptance and
[bootstrap](references/bootstrap.md) for a new root. Skill Creator owns the
[personal skill lifecycle](../osm-skill-creator/references/owner-skills.md).
Ordinary-language requests for local autonomous guardrails also go to
[Skill Creator](../osm-skill-creator/index.md); normal setup does not
depend on an optional guard implementation.

## Boundaries

- Notion is the only supported context home. A legacy folder, vault or
  `AIOS_FORMAT` home is recognized read-only and left untouched; the
  [update procedure](../osm/references/update.md#legacy-file-and-vault-homes)
  gives the honest incompatibility and migration guidance. Setup offers no
  file or vault option.
- Never interrupt unrelated work or restart established setup. Do not install
  anything or change global settings unless the current task authorizes it. Preserve unrelated instructions, secrets and
  configuration keys.
- New setups use the clean six-line bridge without HTML comment markers; the
  official Notion plugin requires no local state files. Earlier adapter state
  stays readable ([migration](references/migration.md)).
