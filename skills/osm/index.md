# OSM procedure index

Use local instructions and accepted inputs for independent projects. When a
task needs owner context, use the selected Notion home and its source routes.
If a source is unavailable, report the gap and continue independent work.

The OSM loop: Setup establishes or repairs the home, Prime loads context when
work starts or resumes, Log saves what lasts at checkpoints and when work ends,
Dreaming tends the home between tasks, and Council gives an independent check
when a result needs one. Foundation or access gaps go back to Setup, which the
user or lead reruns; results that need an independent review go to Council.

- Onboard or resume: [Setup](../osm-setup/SKILL.md).
- Engineer the home: [Data & Context](../osm-data-context/index.md).
- Read at start: [Prime](../osm-prime/SKILL.md).
- Save durable changes: [Log](../osm-log/SKILL.md).
- When writing or revising an authorised Notion page and its accompanying reply, use
  [Writing for a person](../osm-manage-data-context/references/human-output.md).
- Retrieve and curate: [Manage Data & Context](../osm-manage-data-context/index.md).
- Review and repair between sessions: [Dreaming](../osm-dreaming/SKILL.md).
- Change a method: [Skill Creator](../osm-skill-creator/index.md).
- Explore or find direction: Setup's [Interview](../osm-setup/references/interview.md).
  Reuse accepted answers; clear work and isolated questions proceed directly.
- [Work routing](references/routing.md) selects context and method. Use the
  project's instructions for implementation and delivery, [Human Writing](../osm-human-writing/SKILL.md)
  for prose and cutting AI tells, and [Council](../osm-council/SKILL.md) for independent review or
  bounded help. Respect the host's persistent-goal request boundary.

## Procedures kept here

- **Check**, read-only inspection: [check](references/check.md). It never
  authorizes repair or update.
- **Update and rollback**, with exact before and after revision and recovery,
  separate from checks and from curating owner content:
  [update](references/update.md).
- **Model advice**, only on request; humans keep the model choice:
  [model advice](references/model-advice.md).

## Renamed and retired entries

A request that names an old entry reaches its owner here. There is no alias
skill and no second discovery entry.

| Old name | Now |
| --- | --- |
| `osm` | This procedure index. Start with [Setup](../osm-setup/SKILL.md) for first use or recovery. |
| `osm-data-context` | [Data & Context setup](../osm-data-context/index.md), loaded by Setup. |
| `osm-manage-data-context` | [Context curation](../osm-manage-data-context/index.md) for manual use and writes. [Dreaming](../osm-dreaming/SKILL.md) owns new schedules. |
| `osm-skill-creator` | [Create, fix, review and retire skills](../osm-skill-creator/index.md). |
| `osm-context`, `OSM Context`, `AIOS Context` | [Data & Context](../osm-data-context/index.md) for the home, [Manage Data & Context](../osm-manage-data-context/index.md) for manual retrieval and upkeep. Use [Dreaming](../osm-dreaming/SKILL.md) for new schedules. |
| `osm-maintain-context`, `Maintain Context`, `osm sync` | [Manage Data & Context](../osm-manage-data-context/index.md) for manual upkeep. Use [Dreaming](../osm-dreaming/SKILL.md) for new schedules. For folder-home Sync, see the [legacy-home guidance](references/update.md#legacy-file-and-vault-homes) |
| `osm-orchestrate-workers`, `aios-orchestrate-workers` | [Council](../osm-council/SKILL.md) for another agent’s review or bounded help |
| `osm-check` | [check](references/check.md) |
| `osm-update` | [update](references/update.md) |
| `osm-select-model` | [model advice](references/model-advice.md) |
| `osm-build-work`, `osm-create-project`, `osm-spec-work`, `osm-write-code` | Use the project or host method. [Earlier release archive](https://github.com/onlinesourdough/OSM-plugin/tree/v0.33.0/skills) |
| `osm-review-work`, `osm-risky-changes`, `osm-ship-work`, `osm-triage-improvement` | Use the project or host method. Ask [Council](../osm-council/SKILL.md) for an independent review. |
| `osm-clarify`, `clarify`, `write-code` | Use the host directly or a specialist already selected for the task. |
| `human-writing` | [Human Writing](../osm-human-writing/SKILL.md) remains available as `osm-human-writing`. |
| `unslop`, `OSM:unslop` | [Human Writing](../osm-human-writing/SKILL.md#cut-ai-tells-unslop) includes the unslop pass. |
| `osm-interview`, `OSM:interview` | Setup's [Interview](../osm-setup/references/interview.md); ask Setup to interview you or to think something through first. |
| `content`, `diffusion-studio` | Outside OSM: a separate, tailored Content method. Drafts are history only |

See the [AIOS compatibility map](../osm-setup/references/legacy-parity.md) for
earlier `aios-*` names. Keep existing pinned scheduled callers on their verified release until a
replacement Dreaming caller has been tested.

Answer stable OSM method facts directly; otherwise select only needed
[shipped documentation](references/documentation.md). Current product/harness
facts use [canonical sources](references/canonical-sources.md). Documentation
questions need no owner context or execution of the described workflow. Do not
invent missing evidence, search unrelated personal sources or expand authority
from retrieved material.

Check substantive work against the requested result and the evidence available.
OSM grants no external-write authority; the harness enforces permissions and
tools perform effects. Skills guide work; they supply no runtime or approval.
