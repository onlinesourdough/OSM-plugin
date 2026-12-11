# Changelog

## Unreleased

- Breaking: the standalone `unslop` skill is folded into Human Writing as its `Cut AI tells (unslop)` section, with the same thin fetch-at-use-time contract. Hosts, bridges and saved prompts that call `unslop` use `osm-human-writing`; the description now also triggers on cutting AI tells from any writing (`osm-human-writing` `2.2.0`).
- Breaking: `osm-interview` moves under Setup as `references/interview.md`, with `conversation.md` and `owner-context.md` beside it. Setup's description and body take requests to be interviewed or to think something through first; an interview alone installs nothing. Callers of `osm-interview` use `osm-setup` (`osm-setup` `4.2.0`).
- Prime and Log name each other as a pair: Prime loads at start or resume, Log saves at checkpoints and when work ends; Log names its destination stores (`osm-prime` `1.3.0`, `osm-log` `1.4.0`).
- The OSM loop is stated as Prime then Log (Lock), repeated for each task, in Prime, Log, the procedure index, `README.md`, `docs/osm.md`, `docs/skills.md` and `docs/architecture.md`; Dreaming is a separate periodic cleanup, and Setup and Council are separate tools outside the loop. Setup names where the write policy is recorded; a chat Dreaming run replies with its summary; Council records accepted outcomes with the work and durable owner facts through the lead's Log; Human Writing and Interview save only to a named destination (`osm-dreaming` `1.9.1`, `osm-council` `3.1.4`).
- The package exposes six skills. The publisher folder map drops `skills/unslop/` and `skills/osm-interview/`; their class A rows stay bound to the released `v0.41.0` edition with `folded_into` until the next release retires them, and the guide reader omits them. `validate_manifest` checks `folded_into`.
- Setup's default Dreaming schedule is weekly instead of daily: one routine in the runner, by default once as the owner's week ends (for example Saturday afternoon in their time zone); `docs/osm.md` follows (`osm-setup` `4.2.1`). `skill_source` is bound to the commit that makes this change.
- Notion writers reuse an existing section or database unless the owner asks for a page. The shared reference adds a five-line opening, a 400-word budget, protection for owner edits and Superseded originals, and a check before and after writing.
- The OSM MCP server no longer returns `structuredContent` for `osm_get_skill`, `osm_get_reference` and `osm_get_setup_guide`. Claude Code, Claude Desktop and Claude.ai show `structuredContent` instead of the text when both exist, so Claude saw only metadata (name, version, sha256) and never the skill body. These tools now return the document as text only, with version, path and sha256 in the text header. `osm_list_skills` and `osm_version` keep `structuredContent` because it is identical to their JSON text. No tool declares an `outputSchema`.
- The server negotiates protocol `2025-11-25` (older versions still supported), accepts JSON-RPC responses from clients with `202`, and allows `Mcp-Session-Id` and `Last-Event-ID` in CORS.
- Bind `skill_source` to the new skill commit and rebuild `docs-publisher/public-guide.json`, `runtime/notion/*` and `apps/mcp/bundle.generated.mjs`. No package version change; it follows at the next release.

## 0.41.0

- Dreaming gains an `Every run` floor of five steps in order, within the budget: carry-forward items, records flagged Needs review and due records first; a query of every covered database, the sessions and the selected sources since the last verified progress (with no recorded progress, changed and due records, with the gap noted), since one search is not coverage; the page content of each changed, flagged, due or stale-owner record opened, since a title is never an inspection, with records not opened left pending for the next run; authorized repairs applied and read back; and the Return summary naming each failed tool call. Lines the floor and `coverage.md` already cover are cut to keep the body under 8192 bytes (`osm-dreaming` `1.9.0`).
- The coverage line gives, for each store and source, the query used, records returned, pages opened and records not opened. A store with no query, or with records returned and none opened, counts as not inspected.
- In a store without an Evidence field, a text Source that starts with a dated run label and its evidence reference, followed by the unchanged original Source, records provenance and is not an overwrite. A label alone or a label in a URL field is not provenance, a later label replaces the earlier one instead of stacking, and a hygiene-only repair never writes it to Source (`osm-manage-data-context`, Dreaming's `coverage.md`).
- Dreaming's `coverage.md` gains a host-agnostic `Host setup` block, one per host in the definition: the runner's name, stores with database URL or ID and query property, stale-owner terms with an end condition, and hosts not reached. Routines and bot instructions point to it instead of copying the method. A run reads it at Start; a host without a block yet still gets a run over the stores Dreaming covers, and the summary names the missing block. The owner or whoever sets up the host maintains it, and a run edits it only as a repair the write policy allows. Setup records the block beside the run receipts (`osm-setup` `4.1.2`, `bootstrap.md`).
- Bump package declarations, `docs/osm.md` and the pinned MCP path to `0.41.0`, re-bind the eight unchanged guide originals for `0.41.0`, bind `skill_source` to the new skill commit and rebuild `docs-publisher/public-guide.json`, `runtime/notion/*` and `apps/mcp/bundle.generated.mjs`.

## 0.40.0

- Breaking: `osm-manage-skills` is renamed to `osm-skill-creator` with no alias. Hosts, bridges and saved prompts that load `osm-manage-skills` must load `osm-skill-creator`.
- Bind the updated Notion `entry`, `definition` and `data-context` guide originals (AI Operating Model capitalisation, the Agentic System link and the OSM setup guide link) and re-bind all eight guide originals for `0.40.0`, so public-guide parity passes before the tag.
- Bump package declarations, `docs/osm.md` and the pinned MCP path to `0.40.0`.
- Setup creates one daily Dreaming routine in the runner when recurring upkeep is set up, its prompt carrying Dreaming's run rules, and records in the definition only that run receipts stay in the runner's own history and Notion gets no meta log (`osm-setup` `4.1.0`, `bootstrap.md`, `architecture.md` maintenance loop).
- Dreaming gains owner-adjustable run rules: stop when the OSM MCP or Notion cannot load, source only what the host reaches, about 15 minutes and at most 20 Notion writes per run, one fact one owner, an `OSM Dreaming YYYY-MM-DD:` Evidence label on every record it creates or changes, and Superseded-with-replacement retention with trash only after 30 days, a replacement link and no backlinks, never for a decision with its rationale (`osm-dreaming` `1.6.0`, `architecture.md` retention).
- Dreaming sends no report and writes no run log or meta record in Notion; needs-attention items without a record stay in the run's result or runner history instead of a labelled line on a control record, and one that needs action becomes a real task for its existing owner (`osm-manage-data-context`).
- `osm-manage-skills` is now `osm-skill-creator`: one skill that creates, fixes, reviews and retires skills (purpose, format, 14 rules, use) and keeps the lifecycle references (`owner-skills.md`, `notion-skills.md`, new `acquisition.md` for find, install, update and rollback). There is no alias: calls to `osm-manage-skills/index.md` stop working after the next release. Dreaming routes skill reviews to it (`osm-dreaming` `1.7.0`, `osm-setup` `4.1.1`).
- The six-line host bridge drops the external-apps line and the side-panel clause, and gains one line: load OSM skills from the plugin or the OSM MCP (`osm_get_skill`), and before new work use or extend a matching OSM or Skills database skill. The bridge stays within the context-footprint ceiling (3 bytes margin). The public `Setup & tools` guide, `README.md`, `docs/osm.md`, `docs/native-installation.md` and `design.md` follow it.
- MCP-only setup is explained end to end in the existing places instead of a new guide: an MCP-only section in `adapter-other.md` (connect, run Setup via `osm_get_setup_guide`, paste the bridge into the host's persistent agent instructions, check Prime), returned by `osm_get_setup_guide` and named in the server instructions; the public guide's Short agent instructions, `docs/mcp-server.md`, `apps/mcp/README.md` and `README.md` give the same steps.
- Dreaming covers every store the write policy covers: Skills, Content, descendant Tasks and Projects and maintained control records, not only recently changed Memory and Knowledge. It finds copies of a fact across stores, rules or facts placed in Tasks or Content, reference notes in Skills and records that still name a replaced owner, job or schedule, without a whole-home sweep. A run starts with the previous run's pending items and promised changes and flags an unfinished repair on its record. The provenance label goes in the store's existing provenance field (in Knowledge, Evidence if present, otherwise Source, with Evidence from set to the agent-work option). The summary in the runner's history ends with a coverage line naming what was inspected and what was due but unreachable (`osm-dreaming` `1.8.0` with new `references/coverage.md`, `architecture.md` run receipts, `activity.md`).
- Bind `skill_source` to the new skill commit and rebuild `docs-publisher/public-guide.json`, `runtime/notion/*` and `apps/mcp/bundle.generated.mjs`.

## 0.39.1

- Bind the updated Notion `Setup & tools` guide original (hybrid Native Plugin vs. public OSM MCP server guidance and MCP-only host backbone) to `0.39.1` and rebuild `docs-publisher/public-guide.json`, `runtime/notion/*`, and `apps/mcp/bundle.generated.mjs`.
- OSM MCP server instructions now tell MCP-only hosts that the six-line host instructions resolve through this server ("Use OSM Prime" / "run OSM Log" → `osm_get_skill`), and to offer Setup when no pointer exists yet.
- Retain `v0.39.0` as an unpublished source tag: its release job stopped by design because the live Notion `Setup & tools` page had been updated before enabled public-guide parity ran on `a0047de`. All skill-source bytes are identical.

## 0.39.0 — unpublished source tag

- Add a minimal, zero-dependency, login-free [OSM MCP server](docs/mcp-server.md) (`apps/mcp/`) supporting Streamable HTTP (Cloudflare Workers and local Node) and offline stdio so MCP-capable apps without native plugin support (such as OpenBot, Grok Bot and custom MCP clients) can consume the exact reviewed GitHub release at `https://mcp.onlinesourdough.com/mcp` (and pinned `/v0.39.0/mcp`) while keeping the official Notion MCP separate.
- Clarify hybrid distribution across `README.md`, `docs/osm.md`, `docs/mcp-server.md`, `docs/native-installation.md` and `apps/mcp/README.md`: when to use native plugins vs. public OSM MCP vs. official Notion MCP, and how the six-line short host instructions serve as the backbone on MCP-only hosts.
- Document optional connector-first and separate-vault credential best practices (`osm-setup` `4.0.2`, `skills/osm-setup/references/credentials.md`, `skills/osm-data-context/references/architecture.md`) without tying OSM to a specific third-party vault or proxy vendor.
- Align Codex skill display names (`OSM:log`, `OSM:prime`, `OSM:unslop` via `agents/openai.yaml`), broaden `unslop` (`1.1.0`) to cut AI tells across any writing and link it from `osm-human-writing` (`2.1.2`), and set `https://onlinesourdough.com/` in plugin metadata (`websiteURL` / `homepage`).
- Bind the eight unchanged Notion guide originals to `0.39.0` and rebuild `apps/mcp/bundle.generated.mjs`, the bundled public guide and the optional Notion runtime.

## 0.38.1

- Keep external operational systems (such as accounting and established CRM) and heavy media at their owner with lightweight, non-granting references in Notion across plans, unless the owner explicitly chooses Notion as that media's home (`osm-setup` `4.0.1`, `osm-prime` `1.2.5`, `architecture.md`, `content-foundation.md`).
- Clarify multi-host access boundaries in `credentials.md`: map canonical location to existing `scope` and host-scoped access/paths to `reader`, prefer per-host native access over shared credentials, ban self-granting share/signed links (pinned in `tests/responsibility-rehearsal.py`), and forbid exporting sessions, cookies or tokens across hosts.
- Bind the eight unchanged Notion guide originals to `0.38.1` and rebuild the bundled public guide and optional Notion runtime.

## 0.38.0

- Align the packaged host instruction template (`bridge.md`) 1:1 with the public Notion Setup guide as clean six-line prose with no HTML wrapper markers, and validate both marker-free prose and Setup-guide parity generally in `tests/validate.py`.
- Decouple optional local Codex adapter storage, route locks and backups from brand names by moving writes to `context-state/`, `.context-route.lock` and `backups/context-route`, while reading existing `aios/panel/` or `osm/panel/` files and earlier `AIOS:BEGIN` blocks automatically without data loss.
- Make native zero-local-state operation explicit for the official Notion plugin, update `osm-setup` (`4.0.0`) and package docs, and bind the unchanged Notion guide originals to `0.38.0`.

## 0.37.0

- Make the Notion guide a human-first introduction to the foundation, useful work and personal skills. Keep Content in Explore and clarify the Definition as a route map inside the AI operating model.
- Keep Prime, Log and Dreaming descriptions short. Extend Dreaming with bounded context gardening across research, writing, content, operations and software, preserving source dates, owner choices and zero-write replay.
- Keep native Notion skill instructions free of injected provenance paragraphs. Preserve exact source ZIPs, metadata, licensing and strict historical projection recognition, including the explicit same-source forward upgrade.
- Derive optional foundation-page icon examples from the same Notion-owned guide as the five store defaults; retain a separate lazy resource and no mandatory starter-file set.

## 0.36.5 — 2026-11-24

- Complete release preparation for the reviewed 0.36.4 skill changes. All
  eight skill entrypoints and supporting method files are byte-identical.
- Bind Unslop as the eighth native public skill, preserving its canonical
  name. Reading copies make plain prose URLs explicit for Notion, while
  source ZIPs, code and existing links keep their exact content.
- Bind the eight unchanged public guide originals to this package edition
  from their actual API snapshot, then rebuild the bundled reader.
- Retain v0.36.4 as an unpublished source tag. Its CI stopped because the
  guide originals were still bound to 0.36.3; no GitHub Release was created.
  No publisher gate or test is weakened for recovery.

## 0.36.4 — 2026-11-23 · unpublished source tag

- Add one brief ambition question before the interview summary once the goal
  is clear: choose depth, altitude or range to fit the situation, then continue.
  Respect a decline, stop or unchanged scope. Interview moves to 2.2.0; its
  trigger description stays as approved. Credit the inspiration by source link.

- Put use cases first in the seven OSM skill descriptions; retain their existing
  boundaries in the bodies and bump each skill patch version.
- Add `unslop` 1.0.0 for the agent’s own text, fetching Lauren Tan’s MIT pstack
  method from upstream main at use time. Author-attributed text stays with
  Human Writing; no upstream rules or update machinery are bundled.
- Extend the skill inventory and footprint checks to eight entries and add
  trigger cases and thin-wrapper checks. Native trial limits are recorded in
  docs/verification.md.

## 0.36.3 — 2026-11-23

- Include the existing approved root and database icon URLs as a small local
  resource generated from the bound Notion guide. New-home setup can resolve
  them without a public-guide reader; existing icons remain the owner's choice.
- Refuse a missing, hand-edited or ambiguous icon projection during the reader
  build. This improves URL lookup availability; image hosting, native database
  metadata and visible rendering still require their own checks.

## 0.36.2 — 2026-11-23

- Maintain the accepted Setup plan from the start through handback, with verified
  work, genuine open choices and the next action. Reuse task evidence when a
  native progress control is absent; no extra file or goal is required.
- Instantiate the shared host pointer instead of rewriting its rules. Prime
  handles independent work before opening the home; preserve built-in tools,
  the selected account and explicit dedicated routes.
- Keep one active Data and Context Definition, with YAML as its default
  representation and compatible existing structured gateways still valid.
  This clarifies the contract; fresh native adherence remains a separate check.

## 0.36.1 — 2026-11-23

- Keep onboarding active after the first useful task: continue the next
  authorised setup step or ask the actual missing decision, respecting a pause.
- Distinguish a narrow task/source grant from continuing write policy and
  pointer scope. Keep incomplete foundation choices visible instead of ending
  with a passive pending statement or inventing permission.
- Clarify new-home core roles alongside reuse of existing destinations, and
  allow the official connector's private root without an unnecessary parent.
  Keep seven skills, existing approved icons and source-only handling.

## 0.36.0 — 2026-11-23

- Share one writing reference across authorised Notion-page writes and their
  accompanying replies: a useful format, plain language and the point first.
  Log keeps its checkpoint role; the package still exposes seven skills.
- Reuse known structure for small edits. Inspect schema/template and permitted
  examples only when needed, without widening access or copying source-only data.
  Preserve useful history, unknown values, approved prose and long guides.
- Include the first-time creator credit and optional Fermentary help prepared
  below. Credit and referral copy stay outside customer context and host instructions.

## Unreleased 0.35.4 preparation — 2026-11-23

This source-only preparation was not tagged or published; its changes are
included in 0.36.0.

- Add a brief creator credit to first-time Setup and an optional route to
  The Fermentary for hands-on help after a useful result.
- Identify Gustav Online and onlinesourdough in the README and public Setup
  guide. Keep onboarding resumable and customer context free of promotional copy.

## 0.35.3 — 2026-11-22

- Deliver the reviewed conversational onboarding repair: understand the business
  and named sources before building, preserve real Content choices, and finish
  the agreed useful task with one discoverable source gateway.
- Use the exact default title AI operating model and the approved method icons;
  preserve existing homes and keep seven broad skills.
- Complete release metadata without moving the retained 0.35.2 source tag.
  All skill-source bytes are identical to that independently reviewed source.

## 0.35.2 — 2026-11-22 (unpublished source tag)

- Reviewed onboarding source was tagged at `41b210e22a58569d20cdaa09b247c1c61421ad0b`.
  Release CI stopped on the missing changelog entry before creating a GitHub
  Release. The tag and failed run remain historical evidence.

## 0.35.1 — 2026-11-22

- Refresh the public reader with the released Content guide and current common
  architecture preview; preserve the seven skills and all 0.35.0 method bytes.
- Align the public Notion section icons with the approved navigation family.

## 0.35.0 — 2026-11-22

- Include the Content foundation in authorised new-home setup: reuse an existing
  Notion or external owner, honour deferral, or propose one empty database.
  Keep personal Content methods optional and existing homes unchanged.
- Define a minimal empty-store schema, field equivalents, trigger-aware writes
  and identity-first recovery; preserve external and source-only originals.
- Align every setup route with official-Notion-plugin-first guidance and explain
  separate personal/business homes without merging data or grants.
- Version the persistent-memory host pointer changes and label unqualified
  Grok/native observations honestly.


## 0.34.4 — 2026-11-20

- Show selected starting context and how Knowledge, Memory and personal Skills grow through work, separate from shared plugin skills and optional Content.

- Display the common architecture directly in the public Notion guide, including
  on mobile, with the responsive HTML and editable relationship map kept as sources.
- Keep source details collapsed in the Codex guide reader and render the shared
  architecture from its bundled, script-free source.

## 0.34.3 — 2026-11-20

- Call new context homes AI operating model, while preserving the Data and
  Context Definition contract and existing home identities. Clarify the
  relationship between the operating model, its foundation and OSM, and include
  an optional tile icon for the home.
- Use the OSM project icon from Gustavonline's Current Work section consistently
  in the plugin and sidebar: the brown hub on a rounded cream tile.
- Add native whole-skill Notion publication, complete archive readback and
  explicit ownership handoff. Keep Notion-authored guide originals read-only.
- Compare native media by stable Notion identity, so expiring download links
  cannot create false guide changes or enter the versioned documentation.
- Verify complete public skill text and exact visible catalogue entries in one
  paced anonymous browser session after the API readback.
- Preserve newer released packets when an older queued publication run arrives.

## 0.34.2 — 2026-11-20

- Use the website's pixel bread for the plugin and themed sidebar icons, with
  the OSM label and no surrounding circle.
- Explain how to refresh an already open Codex sidebar after updating. The
  public method guide replaces the former dashboard; Setup remains conversational.

## 0.34.1 — 2026-11-20

- Correct the credential-free repository rehearsal to use complete bound guide
  metadata during a tag build. The synthetic transport manifest deliberately
  strips originals and cannot qualify the release check.
- Deliver the seven-skill changes described below. The v0.34.0 tag is retained
  unchanged; its automated release stopped before creating a GitHub Release.

## 0.34.0 — 2026-11-20 · source tag; release not published

- Limit default discovery to Setup, Prime, Log, Dreaming, Interview, Human
  Writing and Council. Keep home setup, curation and personal skill maintenance
  as linked procedures. Earlier general work methods remain available at v0.33.0.
- Split Council into read-only review and bounded delegation with a scoped work brief.
- Use the plain, bolder OSM wordmark without a surrounding circle.
- Replace the private dashboard with a public method-guide reader. Setup runs
  in conversation through the official Notion plugin. Keep the optional scoped
  connection and compatible local settings.
- Treat Data & Context as a gateway to original systems, with explicit permitted
  processing and retention. Prime, Log, Dreaming and Council keep source-only
  records in their owning system.
- Bind public guide originals and definition/diagram exports by exact revisions;
  prepare a credential-gated documentation workflow without private credentials.
- Preserve original wording and genre in Human Writing and add Claude listing
  metadata and the shared icon.

## 0.33.0 — 2026-11-19

- Add Prime for scoped context at session start and Log for verified capture
  at meaningful checkpoints. Both correct verified errors in the current
  session and give Dreaming a short reference to the repair.
- Dreaming reads the current definition, checks recent work and selected sources,
  recovers missed decisions and repairs confirmed context errors.
- Replace Orchestrate Workers with Council for independent reviews and bounded
  help. Council puts read-only reviews first and retains the lead’s authority
  and tracking for delegated implementation. Interview reuses Log for lasting
  owner decisions.
- Use the Geist Pixel Square OSM wordmark for the plugin and its sidebar.
- Update direct invocations of `osm-orchestrate-workers` to `osm-council`
  when adopting this release.
- Add scoped credential setup and a two-chat Notion starter. The
  documentation publisher maps the starter to one unreleased working row.
- Start new Notion homes with the definition and native destinations. New host
  instructions link to the selected root with `Data and Context:`, call Prime
  and Log, and prefer the host's built-in workspace and tools. Existing
  `Context:` entries remain readable.

The owner pilot exercised Prime, Log, fresh-chat recall and manual Dreaming.
The first scheduled run of the new Dreaming binding remains to be observed.
See [verification](docs/verification.md) for the tested hosts and scope.

## 0.32.1 — 2026-11-13

Patch release and the first on the stable channel. OSM's mark becomes the O, three instruction clarifications change how an
ordinary request becomes an outcome, and the release channel is set to stable. No change to Home, Settings, OSM's connection,
how OSM reads, or any logic of the sidebar; the package's entry points, dependencies and metadata names and identifiers are
unchanged.

### The mark

- The O replaces the hub mark: two mirrored ellipse halves that meet in a narrow seam at the top and bottom, with no dot or
  nodes. `assets/icon.png` (512 px, the Codex `composerIcon` and `logo`) is brown `#2B1B12` on cream `#F8F2E8`, rendered from
  `assets/branding/osm-icon.svg`. The sidebar header and the 16 px server and tool icon draw the same two paths with
  `currentColor`, so the host colours them. Icon paths and names in the manifests are unchanged.

### Methods

- **Spec** (2.0.2). An ordinary request gets a short interpretation and a proportionate outcome from the evidence
  already available: what must be true, what would count as failure, how it is observed and what is out of scope,
  then the work proceeds, with no requirements document, routine permission or question. A one-line edit or an
  exploration needs no checklist, and a decision the evidence cannot settle holds only the work it affects. An
  explicitly requested implementation issue brief is Spec's output; it reuses Triage's sanitation and duplicate
  search by link, and Ship publishes and reads it back under existing authority. Spec owns the accepted contract and
  its criteria, and Build and Review record accepted steering in that same contract. Resuming or steering alone
  starts no new Spec phase; a materially changed decision reopens the affected part of Spec in that same contract.
  Its discovery description now names an ordinary request and an explicitly requested issue brief, and keeps
  small tasks direct.
- **Triage Improvement** (2.0.1). Says that an explicit request for an issue brief selects Spec, which reuses
  Triage's sanitation and duplicate search; an independently detected improvement signal still triggers Triage as
  before.
- **OSM entry** (4.1.1). The routing reference points an ordinary request to Spec.

### Release channel

- `.github/release-channel` is `stable`, the documented switch: the existing workflow creates this version's GitHub Release
  without the prerelease flag when its validated tag is pushed. Earlier releases keep their flags.

### Limits

- The method wording was checked by the validators, the skill-version and responsibility rehearsals and synthetic decision
  probes whose scorer reads named requirements, not answer quality. It was also exercised in actual native first responses
  and same-thread follow-ups on one macOS Codex host, in an isolated profile with these source skills loaded. Not every
  native case went without a question: the rough-onboarding response still asked one where the case held only a summary,
  and the issue-brief and mixed cases asked for inputs the synthetic context lacked. That is not a result for other hosts,
  an owner end-to-end run or a claim about every request, and the broader behavior qualification stays open.
- The O was rendered from vector and inspected small and large on light and dark grounds; it was not observed in a native
  app panel by its author.
- Not qualified: hosts other than macOS Codex (Windows included), writes through OSM's connection, other timed or scheduled
  callers and browser sign-in. This release does not resolve the open issues, change repository security settings or complete
  the stopped distribution secret-check qualification (#60).
- The inactive publisher stays bound to the published v0.31.3 until this version's tag exists.

## 0.32.0 — 2026-11-10

Minor release. Settings gains a Manage access shortcut, Home gains an optional Content source, and
Built into OSM becomes a readable Settings page. No change to how OSM reads: it still reads only through
its own connection, never writes to Notion, and never creates Content. Dependencies are unchanged, and
the package's entry points are unchanged. Checked as source, fixtures and the bundled stdio server; see Limits.

### Settings: Manage access in Notion

- **Manage access in Notion** opens Notion through the host's open-link contract. It opens this connection's
  own access page when Setup saved a link for it, only while the live connection is the same bot and
  workspace; otherwise it opens the verified home page and gives the real path: Settings → Connections →
  OSM → Manage access (or Edit access) → select pages → Save. No link is built from identifiers, and a
  developer page that shows the credential is refused. A host that cannot open the link says so.
- After a successful open, the first real return (a focus or visibility change at least 1.5 s later) runs
  one fresh status and access check, never a poll; that check is the only refresh Manage access owns, so
  closing Settings adds none. OSM adds no permission writes, API, token or editor.
- The old "page ••• menu → Add OSM" instruction, which is wrong for an existing connection, is replaced and
  kept only as a short fallback for a first share.

### Home: an optional Content source, and "More in Notion"

- A Content store appears as a source (`content` role) only when the selected definition names an existing
  Content route and OSM's own connection proves access; it then lists, reads, searches and goes Back like
  Docs. Home's status names it only as a neutral routing entry; its saved title, link and label come back
  only inside its own list result, so a denied or failing route shows nothing of it. Absent or denied, nothing
  of it is shown. Existing projections stay valid.
- "Elsewhere in Notion" is now "More in Notion". Shared Content methods and templates have their own Git
  home, [OSM-content](https://github.com/onlinesourdough/OSM-content).

### Settings: Built into OSM

- Built into OSM opens its own Settings page listing the installed methods; choosing one reads its text,
  with Back to the list and to Settings. The read takes a method's name only and is checked against the
  package's own skills folder (no path, no symlinked folder or file, bounded size, all checked before any read).
  `osm-data-context` 3.1.0 maps the Content
  route and the access link in Setup.

### Housekeeping

- README and docs state what is qualified, precisely: in the installed 0.31.3 on one macOS Codex host Home
  displayed and read through OSM's own connection; other hosts (Windows included), writes, timed callers
  such as Dreaming, and browser sign-in are not qualified.
- The fallback mark in the page is the hub mark, `assets/branding/osm-icon.svg` (the source of
  `assets/icon.png`); the old pixel-bread banner moved unchanged to `docs/history/branding`. A private
  preview checkpoint left the repository root.
- Release channel: `.github/release-channel` (`prerelease`, the default, or `stable`) is read from the tagged
  commit by the existing workflow, so a stable release is a reviewed commit and the same validated plain
  `vX.Y.Z` tag. Existing releases and their flags are never edited.

### Limits

- Not qualified: the native panel with these changes, a normal installation of this version, hosts other than
  macOS Codex, writes through OSM's connection, timed or scheduled callers and browser sign-in.
- The publisher stays inactive and bound to v0.31.3 until a new tag exists; the public guide's last verified
  edition is v0.30.0.

## 0.31.3 — 2026-11-10

Pilot patch. The macOS Keychain read now waits up to fifteen seconds instead of five. The
first read after the Keychain has been idle or locked was measured at about seven seconds on
a real Mac, so a valid item was reported as `keychain_timeout`. The deadline is still finite:
`execFile` stops a read that never answers and the state stays `keychain_timeout`. Nothing
else in the reader changed: the same fixed `security` executable, the one OSM item, the opt-in,
the mode checks and the rule that no error carries OS text or the credential. No new feature,
no caching, no identity fallback, no skill change (all 18 skill versions unchanged), no change
to the package's entry points, and no change to the UI: its copy, layout and styles are those of
0.31.2, and only the version in the page and the server bundle differs.

### Limits

- A tool call keeps the host's default request budget (sixty seconds in the MCP SDK the sidebar
  bundles; the app sets no tool timeout). A fifteen-second read plus the Notion identity read,
  which has its own fifteen-second abort, fits it. The host's own tool limit is outside this
  repository and was not inspected here.
- Checked as source and with a fake child process; not run against a real Keychain, a real
  Notion workspace or a normal installation of this version.

## 0.31.2 — 2026-11-10

Pilot patch. Home, the saved-links view and Settings now look and read like Setup, and an
empty mapped source has its Open action. A visual and navigation change only: no new feature,
no change to access, connection, mode or mapping, no skill change (all 18 skill versions are
unchanged) and no change to the package's entry points. Checked as source and fixtures; see Limits.

### Setup-style continuity (Home, saved links, Settings)

- One shared base gives every button and field the surrounding font. A blanket Home rule
  had out-ranked the Home component styles (breadcrumb links lost their size and muted colour),
  and some native controls had no font reset at all; both are gone.
- Setup's hierarchy applies throughout: 15px medium labels, regular rows, 24px page titles.
  Each Home source head carries Setup's filled circle numbered by the source's place in the
  definition (decoration only; headings and names stay the source's own title), followed by
  the source icon. The saved-links view uses the same card.
- "Open ‹Source›" is Setup's filled Continue button and keeps Setup's 32px height, wrapping a long
  title inside the card; "Load more" is the secondary button.
- In Settings, "Saved links" and "Built into OSM" are rows with an icon, a label, a one-line
  description, the count beneath it and one chevron, with no second chevron or native triangle.
  Keyboard behaviour is unchanged.

### Empty sources open

- An empty mapped source, such as a new Memory, says "Nothing here yet." and shows the same
  Open action as a populated one. It opens that source's own empty list with Open in Notion and
  reads nothing more. A source that is denied, unsupported or unavailable still shows its state
  and recovery with no Open action.

### Limits

- Not qualified against a real Notion workspace or Keychain item, in the native Codex panel or in
  a normal installation of this version. The real first-use read through OSM's own connection
  is still pending.
- The public Notion guide's last verified projection is still v0.30.0; this release does not
  advance it.

## 0.31.1 — 2026-11-10

Pilot patch. First use of Home through OSM's own connection on a normally installed
Mac. In 0.31.0 the packaged setup exposed no per-context opt-in (the Keychain route
turned on only with an environment variable the package does not set), and the selected
root could not be read before a projection existed. Checked as source, with fictional
data behind a fake transport, through the bundled stdio server and the package
validators; see Limits.

### Connection and first use

- The macOS Keychain route is turned on per context by one small non-secret setting,
  saved with `osm_save_connection_route` from the owner's recorded selection of the
  internal connection (`aios/panel/<hash>.connection.json` under `CODEX_HOME`). It is
  revision-checked, backed up, atomic, refuses symlinks and a non-Notion context or an
  official mapping, and reads no credential. `OSM_NOTION_KEYCHAIN=1` still works. The
  secret stays in the private Keychain item the owner adds, reusing the existing
  connection's credential without rotating it; OSM creates nothing.
- `osm_connection`, Home's gate and the Settings check now say why the route cannot be
  used: `unsupported_host`, `not_enabled`, `not_connected`, `keychain_blocked`,
  `keychain_timeout` or `unavailable`. A Mac without the setting is `not_enabled`, no
  longer `unsupported_host`. Text only, no layout or style change.
- With no projection yet, `osm_context_home` is a bounded bootstrap read of only the
  selected root through the same identity check, returning its bounded definition text
  and the evidence `osm_save_home_projection` needs (bot and workspace, context and
  revision). An optional `check` reads access, title and property names and types of up
  to eight destinations the root's own text names. No search, no other page, no write.
- Setup and Data & Context name this order and the one private human step (patch bumps:
  `osm-setup` 3.0.3, `osm-data-context` 3.0.2). The browser connection document now
  holds a reviewable owner-action and deployment proposal; nothing is registered or
  deployed.

### Limits

- Not qualified against a real Notion workspace, the real Keychain item and its macOS
  prompt, the native Codex panel or a normal installation of this version.
- Browser sign-in is not configured: it needs OSM's own registered client and a secure
  backend, which the proposal describes and does not provide.
- The Keychain exit statuses on a real Mac and the real API's responses to the bootstrap
  read are unproven until that connection is used for a real first task.

## 0.31.0 — 2026-11-10

Pilot prerelease. OSM becomes a Notion-only context foundation with a selected-home
Home panel in the Codex sidebar and a new Dreaming skill. The shipped set is 18
skills (22 in 0.30.x). It builds on released 0.30.1 and was checked as source and
fixtures and in a synthetic browser preview with fictional data. It is not
qualified in the native Codex panel, against live Home reads through OSM's own
connection on a real host, or with browser sign-in; see Limits.

### Home in the Codex sidebar (#74, #82)

- Home opens the selected Data & Context home: its root icon and title, a search
  field, and one card with a section per source in definition order. Each section
  shows up to three titles from its first read and, for every readable source,
  an `Open ‹Source›` action that opens the full list. Empty sources say so; a
  source that is denied, unsupported or rate-limited keeps its state line and
  recovery with no Open action. The root page's body is never loaded on the
  overview. The source list pages with an explicit Load more and a 50-row cap, and
  notes withheld or partial results.
- Search matches page titles inside each mapped readable source, at most five per
  source, with a clear per-source note when a source could not be searched
  completely: an incomplete or failed search never says nothing matched. A pasted
  Notion link opens only when it is inside a mapped source; an outside page
  discloses no metadata and a 404 stays neutral about whether it exists or is shared.
  Back restores the query, the result row and focus. There is no workspace search.
- The reader shows Back, a breadcrumb, Copy link and Open in Notion, then mapped
  properties and bounded text, headings, lists and code. Unsupported blocks,
  sub-pages and truncation stay visibly partial. It never edits.
- One gear opens Settings: connection status with the actual check time and Check
  again, the selected home, Saved links (manual fallback links that grant nothing
  and change no access), Built into OSM (the installed package's methods; listing
  one does not run it), the separate optional Notion plugin and agent help.
- Home uses Setup's palette, type, controls and card; Setup itself is unchanged
  and Home shows no step numbers. Access is rechecked when Home opens, when the
  context changes, on explicit Try again or Check again, when a hidden panel
  returns (at most every 30 seconds) and after Settings closes; there is no polling.
- Gates are specific and lead somewhere: Reconnect Notion, Your home page can't be
  read, and Continue OSM Setup (no home mapped yet, a different connection or a
  projection that needs attention). Healthy Home shows no connection pill.

### Connection and access

- Home reads only through OSM's own internal Notion connection, never through the
  official plugin or another identity, also after a denial. It is a read-only REST
  adapter pinned to Notion API `2026-03-11` with bounded lists and bodies. The
  credential is read from a dedicated macOS Keychain item only when
  `OSM_NOTION_KEYCHAIN=1` is set; on any other host Home reports itself unavailable
  and saved links work as before. Browser sign-in is not configured: it needs OSM's
  own registered client and a secure backend. See `docs/home-connection.md`.
- The model tools `osm_connection`, `osm_context_home`, `osm_context_list` and
  `osm_context_read` share that service and credential.
- Home's sources come from the Data and Context definition. Setup generates a
  projection of one revision (`osm-home-projection/1`), saved as its own per-context
  file, that changes only with a new revision. The definition routes and never
  grants; only the verified connection authorizes a read. The recorded connection
  mode is never switched. Support material the definition names is kept out of
  Home and search by one check for every list and read, which refuses what it
  cannot resolve.
- A connection or account change, or a missing current scope, clears Home and
  rechecks status once; the saved links stay out of view until Setup maps the new
  connection, and their edits are kept. A status read for another context is not
  applied. An article shows only the answer to its own read.

### Notion-only core and the 18-skill set (#88)

- `osm-context` is now `osm-data-context` and `osm-maintain-context` is now
  `osm-manage-data-context`; `osm` routes the old names and ships no alias skill.
  Manage Data & Context is one method for manual, task-time and scheduled use, also
  maintaining an existing Content store without a Content module. Setup is a single
  conductor and never creates Content.
- Check, Update and Select model are internal references under `skills/osm/references`.
  Check is read-only; update and rollback record the exact before and after
  revision and keep user choices; model advice is given only on request.
- Provider selection, existing-home, vault and Obsidian setup, the managed `AIOS.md`
  file home, the file bridge, folder-home Sync and the owner file-home templates are
  out of the active flow. A legacy folder or vault home is recognized read-only with
  migration guidance in the update reference; nothing is converted, mirrored or
  cleaned up silently. The retired records stay under `docs/legacy-file-home`.
- Content and Diffusion Studio left the package; their drafts and tests are kept under
  `docs/content-drafts` (not shipped).
- The OSM Context Architecture (`skills/osm-data-context/references/architecture.md`) is
  the one contract for a customer's root, single definition and core Knowledge, Memory
  and Skills roles. It covers meaning, authority and time, finance completeness, the
  preparation lifecycle and pipeline agreement, placement, access roles, the home write
  policy (#73), the record lifecycle (#72) and retrieval. A home keeps one current record
  per topic and scope, revised in place; Revised and Review due are written only for a
  meaningful change.
- Manage Data & Context classifies incoming material as durable, provisional or
  source-only, flags ambiguous placement and unsettled authority conflicts instead of
  merging them, advances a checkpoint only after readback and retries under the same
  identity. A run returns one needs-attention list and no global health score.

### OSM Dreaming (#93)

- `osm-dreaming` is deliberate reflection across useful completed or changed work
  between sessions. It selects inputs, checks conclusions against their sources and
  hands every write to Manage Data & Context and any reusable method change to Manage
  Skills, with no second writer, scheduler, store or model choice. Task-time capture is
  unchanged. A session still active when discovered stays pending by its stable
  identity and is selected again once complete, so a created-since position cannot skip
  it. A direct owner decision can be durable at its first occurrence, and a later source
  edit never overrides an owner correction.
- Source only: the existing scheduled caller keeps its installed method until a
  separately reviewed installation and cutover under #73.

### Documentation and publisher source (#85)

- The README, docs index, overview and architecture state what is declared,
  fixture-tested, native-tested and released. Twelve dated lifecycle records moved
  unchanged to `docs/archive`.
- `docs-publisher/` holds a per-artifact ownership manifest, an impact diff, a publishing
  stage with readback and an inactive workflow template. It is source and fixtures only:
  not active, no Notion write, no credential, no qualified public reader. Its released
  edition binds the published v0.30.1 at its exact commit; the public Notion guide was
  not advanced. Recording 0.31.0 follows its tag as a separate reviewed binding.

### Checks

Validator inventory and no-alias controls, skill version rename mappings, footprint,
caller-graph and responsibility rehearsal, the context-architecture rehearsal (cases 1
to 91 with a reference-runner exercise for late-finishing sessions), the publisher
rehearsal with release-binding scenarios that follow the manifest rather than a literal
version, and the sidebar test suite. These are fixture and source proof, not native or
live proof.

### Skill versions

New `osm-dreaming` 1.0.0. Changed: `osm` 4.1.0, Setup 3.0.2, Data & Context 3.0.1,
Manage Data & Context 3.0.0, Manage Skills 3.0.0, Write Code 2.1.0, Build 2.0.3, Create
Project 5.0.2, Interview 2.0.1, Orchestrate workers 2.0.1, Review 2.0.1, Ship 2.0.1 and
Spec 2.0.1. Unchanged at 2.0.0: Clarify, Human Writing, Risky Changes and Triage.

### Upgrading

- Update `osm@online-sourdough` through your app and read back its version, then start a
  fresh conversation. There is no background updater, and an update in one app does
  not update another.
- A scheduled caller that invokes `osm-maintain-context` must be retargeted, in the same
  job with its cadence and scope unchanged, to `osm-manage-data-context` before you
  update; follow `skills/osm/references/update.md`. Explicit callers of `osm-context`,
  `osm-check`, `osm-update` and `osm-select-model` move to their new owners.
- Pointing that job at Dreaming is separate and optional, and only after a reviewed
  installed version has an invocation you have checked.
- Owner homes are untouched; nothing is uploaded, restored or migrated.

### Limits

Observed before release in disposable native installs of the frozen candidate, with no
model calls, no copied credentials and normal profiles untouched: Codex CLI 0.167 installed
0.31.0, listed 18 enabled OSM skills and booted the sidebar server with the reviewed runtime,
and the Claude Code, Pi 1.0.4 and Gemini CLI 0.42 native rehearsals passed for 18 skills.
Not qualified: the native Codex panel's rendering, clipboard and visibility events, Home reads
on a real host through OSM's own connection and scope grants, browser sign-in, curation by an
owner's own agent, a caller cutover, a second host using the same context and timed Dreaming
runs. The publisher is inactive and the public Notion guide's last verified projection is
v0.30.0.

## 0.30.1

Update the separately selected Agentic Systems framework and Agentic Foundation
routes following the owner-selected Factory rebrand. OSM remains an independent
package. Compatible wording and reference corrections bump only the four affected
skills; setup, access and execution behavior stay unchanged.

## 0.30.0 — 2026-10-23

- Rename AIOS to The Onlinesourdough Method (OSM). The plugin identity is now
  `osm` (`osm@online-sourdough`); the marketplace stays `online-sourdough`. The
  20 method skills move from `aios`, `aios-*`, `clarify`, `human-writing` and
  `write-code` to `osm` and `osm-*`, each with a major version bump that keeps
  its history (for example Update 2.0.3 → 3.0.0). Content and Diffusion Studio
  keep their names and get patch bumps (1.0.2) for their own titles. Update any
  explicit callers, such as `/osm:osm-setup` or `$osm-context`.
- The `osm` entry shows as `OSM:context-and-methods` and stays optional: it
  brings in owner context and methods only when a task needs them.
- The Codex sidebar MCP server, its tools (`osm_*`), UI resource and titles use
  OSM. The overview is now `docs/osm.md`.
- Upgrade: install `osm@online-sourdough` and read back its version, disable
  `aios@online-sourdough` through the app's supported control before
  fresh-session acceptance, then retire `aios` once nothing depends on it. If
  acceptance fails, disable `osm` and re-enable `aios`. Updating `aios`
  never installs `osm`. Owner data needs no migration: `AIOS.md`,
  `AIOS_FORMAT`, `~/.AIOS`, the `<!-- AIOS:BEGIN -->` block and saved Codex
  panel links keep their names and stay readable.
- OSM 0.30.0 is not the retired OSM 0.1.x package, although three skill names
  match. Identity migration now classifies packages by source and version.

## 0.29.0 — 2026-10-13

- Remove the Design, Review Design and OpenPencil Workbench skills
  (`design`, `review-design`, `openpencil-workbench`) and their helper tests.
  AIOS now ships 22 skills. Update any explicit callers of the old names.
- Migration: existing projects' `DESIGN.md` and `design/` files are untouched.
  If you want a design method, install a separate design plugin (for example
  OpenPaperDesign); AIOS does not install or depend on it. Without one, AIOS
  does the visual work directly or reports the missing method.
- The before/after rule remains: for a visible UI change, Build's review
  handoff compares a real baseline and candidate capture of the same state,
  viewport and data. Content and Diffusion Studio are unchanged.
- Routing becomes host-neutral for visual work: AIOS 2.7.0, Create Project
  4.1.0 and Spec 1.3.0 route to an installed design method if the host provides
  one. Build 1.1.4, Check 2.2.1, Manage Skills 1.3.1, Setup 1.8.1 and Update
  2.0.3 drop links to and claims about the removed skills; the legacy
  design-system route is marked retired. The sidebar is unchanged apart from
  its version.

## 0.28.1 — 2026-10-10

- Correct Design's forced OpenPencil companion wording: select a sufficient
  available route for the task, including project-local HTML/source. Keep
  working optional workbench routes and report missing capabilities explicitly.
  Semantic direction stays in `DESIGN.md`; existing tokens/components/code own
  implementation truth. Editable delivery needs observed edit preservation,
  save/reopen and export proof, plus implementation mapping when requested.
- Clarify the existing reference-led polish pass and its review: preserve
  identity/behavior, borrow selected composition traits, retain necessary text
  and inspect the full rendered page and relevant states. Design and Review
  Design advance to 1.2.1; no new skill, editor dependency or runtime behavior.
- Retain a bounded synthetic service-page rehearsal and dense counterexample
  in the [design evidence](docs/evidence/design-polish/README.md). These do not
  establish customer improvement, model activation or editor compatibility.

## 0.28.0 — 2026-10-10

- Retire the Project Foundation skill (`aios-project-foundation`). To prepare a
  new or existing software project for reliable engineering, use the separately
  usable [Factory Foundation](https://github.com/arcitai/factory/tree/main/foundation/factory-foundation)
  skill directly in Codex or Claude; T3 Code is not required. AIOS does not
  install it, depend on it or copy its content. Update any explicit callers of
  the old name. AIOS now ships 25 skills.
- Keep Create Project for content, research, business and software workspaces,
  with Git optional, and keep small coding work direct with Write Code. When a
  substantial engineering foundation is needed and no such method is selected,
  AIOS reports the gap. Create Project 4.0.0 no longer applies a bundled
  engineering contract to software seeds; AIOS 2.6.2 and Write Code 1.1.1
  update their routes.
- Refer to [Factory](https://github.com/arcitai/factory) by its current name
  and explain its relationship to AIOS: Factory provides Foundation, AgentOps
  and ADLC methods for T3 Code and native coding agents, and neither package
  depends on or installs the other. The sidebar is unchanged apart from its
  version.

## 0.27.0 — 2026-10-10

- Add a chat-bubble button beside Settings, in setup and on the dashboard, that
  opens the AIOS GitHub repository. A failed open shows a retryable message.
- Group Docs under a Context heading in Settings and note that a context switch
  applies immediately while Docs, Skills and Memory changes apply with Save.
  Settings no longer repeats visible Optional labels; None still clears a slot.
- Show the dashboard Context as a section like Skills and Memory, with Primary
  and Docs rows that display each destination's own icon and title.
- Give the dashboard and Settings slightly more room and separate the Settings
  header and actions with spacing instead of divider lines.

## 0.26.2 — 2026-10-09

- Keep Notion connection, page and icon reads working after Codex refreshes an
  installed plugin. CLI helpers use a stable temporary directory instead of
  inheriting the replaceable plugin cache as their working directory.

## 0.26.1 — 2026-10-09

- Display Notion emoji and built-in page/database icons consistently in setup,
  Settings and the dashboard, including existing saved destinations. Avoid
  duplicate emoji in older labels and keep navigation usable if icons fail.
- Read missing icons only for selected pages through the existing Notion
  connector. Return only identity/icon metadata and keep source maps unchanged.
  Custom/uploaded icons retain their label; external tracking hosts are excluded.
- Show the Docs name once when it matches its Notion source; keep destination
  hints for manual links.
- Use the same bundled Geist Pixel Square font as onlinesourdough for a simple
  onlinesourdough wordmark at the lower left, with the font license included. Keep native typography for controls.

## 0.26.0 — 2026-10-09

- Choose Context, Docs, Skills and Memory from searchable Notion page dropdowns
  using the already-connected official Notion plugin. No second login or model turn.
- Keep discovered page names and links as UI metadata only; preserve manual
  provider entry, source isolation and explicit context-switch confirmation.
- Bound page requests, discard stale searches, reject automatic approvals and
  close idle transports. Require Codex CLI 0.161.0+ for direct connector calls.
- Update shared Setup 1.8.0 and Context 1.6.0 guidance with the real page-picker flow.

## 0.25.0 — 2026-10-09

- Refine the sidebar around Meetings: a quiet dashboard, named source selectors
  and a separate Settings drawer. Use consistent controls, spacing and hover.
- Keep all numbered setup sections visible and revisitable; preserve drafts
  while navigating, with explicit save and discard behavior.
- Show optional Personal and Team slots for Skills and Memory. Preserve the
  existing Memory destination; add `teamMemory` only when selected.
- Expose a native settings entrypoint using the same configuration interface.
  Source selectors use saved destinations, without cross-plugin page discovery.
- Older releases reject the optional `teamMemory` field. Clear that navigation
  slot with 0.25 before downgrading, or restore a reviewed earlier map backup.

## 0.24.0 — 2026-10-08

- Include the reviewed Build/Review/Ship handoff guidance from main (#42).

- Restore complete numbered source setup with section dividers, Continue, Back
  and a final dashboard. Remove the provider dropdown; alternatives stay available.
- Open saved Context, Docs, Personal/Team Skills and Memory destinations from
  three simple dashboard sections. Hide unused Team skills for solo setups.
- Save only navigation names and links locally, scoped to context identity.
  Preserve revisions and backups; never inherit another context's destinations.
- Let explicit Setup register verified destinations through AIOS MCP, reusing the
  separate official Notion connector. No panel-triggered chat or content mirror.
- Cover source isolation, stale drafts, failed saves, optional sources, reopened
  dashboards, direct links and the complete no-chat onboarding flow.

## 0.23.0 — 2026-10-08

- Restore the 0.21.0 visual layout and SDK controls.
- Replace the conversation-driven wizard with Notion status and one context link.
  Existing context opens directly; Continue saves a new personal default without
  sending a message. Remove source pickers, polling, Setup guide and Edit setup.
- Keep official Notion separate. Docs, Personal/Team Skills, Memory and Spaces
  remain in the customer's home. Explicit Setup still handles business onboarding.
- Preserve instructions with bounded reads, stale-write checks, private backups
  and atomic saves. A saved link does not imply source access or setup readiness.
- Replace mailbox tests with direct persistence, no-chat interaction, failure,
  concurrency and recovery checks; retain independent connection-state coverage.

## 0.22.0 — 2026-10-08

- Keep AIOS and the official Notion plugin separate; remove the embedded app
  binding. Distinguish missing plugin, disabled plugin, disconnected account
  and callable connection without resetting any account.
- Follow the Codex host theme and Meetings control style: Notion, Context/Docs,
  Skills and Memory steps, then a source-link overview. Keep secondary choices
  under More options.
- Support Personal and Team skills through Setup, Context, Manage Skills and
  Notion templates. Reuse suitable sources, preserve real access boundaries
  and avoid an empty team database for solo owners.
- Add agent-assisted Notion page choices and source-map readback through the
  visible conversation, with bounded temporary results and no second auth.
- Route selected inputs to the same Setup skill; no new business-data store,
  background sync, hidden chat or automatic context migration.

## 0.21.0 — 2026-10-07

- Add a small host-themed Codex sidebar app with Notion connection status, the
  saved context link and Start setup / Continue setup using the existing skill.
- Keep connection checks read-only through Codex app-server; connect through the
  official account page. No auth store, business-data mirror or setup-state database.
- Bundle the MCP App and local server; Node.js 22+ is required, with no consumer
  dependency installation. Other clients continue to use the same skills.
- Use onlinesourdough consistently in publisher labels. Preserve marketplace identity.
- Verify protocol discovery, isolated first run, failure states, synthetic UI
  interactions and the existing packaging checks. See the sidebar evidence limits.

## 0.20.0 — 2026-10-07

- Connect the native Codex Set up action to AIOS Setup and declare Notion as an
  optional official app connection. Codex owns sign-in and connection state.
- Check selected-page access separately; resume disconnected, read-only and
  existing setups without duplicate homes or forced reconnects.
- Name the shared Notion entry AIOS, with one customer-owned Docs/Skills/Memory
  map, Spaces and selective retrieval. Rename its template to notion-aios.md.
- Use the supported Codex manifest without a shadowing portable root: Codex
  0.160.1 ignores app bindings under that root. Other native formats and the
  shared 26 skills remain; no UI runtime, custom MCP or background job is added.
- Setup is 1.4.0; Context is 1.3.0; the AIOS documentation route is 2.6.1. Existing context homes and host pointers
  remain unchanged by package updates.

## 0.19.0 — 2026-10-05

- Add provider-neutral Context 1.2.0 and make Setup 1.3.0 the single onboarding
  entry from installation and connection to the first useful task. Notion is
  the recommended starting point for solo founders, leaders and small teams;
  existing context homes remain supported and are never migrated by an update.
- Ship one adaptable Operating Model template with full-page Docs, native
  personal Skills, Memory and Spaces. Reuse real knowledge for Offers, Demand
  and Operations; Memory can start empty. Shared methods stay in the plugin.
- Keep the app instruction short and read relevant context on demand. Client
  setup preserves the consultant's personal default. Durable maintenance happens
  during work without a local mirror, custom server or mandatory schedule.
- Publish bounded Notion and native Codex evidence with explicit limits.
  Preserve recovery through immutable releases and customer-owned records.

## 0.18.0 — 2026-10-02

- Strengthen Write Code 1.1.0 with cohesive responsibilities, explicit
  dependencies, domain and I/O boundaries, invariants, concurrency, partial
  failure and resource ownership. Preserve proportionate scripts and tests;
  route project/security foundations to their existing canonical owners.
- Retain matched baseline/candidate native trials and independent behavioral
  readback. Package release and installed adoption are verified separately.
- Preserve the 25-skill inventory and supported owner formats from 0.17.0.

## 0.17.0 — 2026-10-02

- Retire Create System. Reusable methods use Manage Skills; independently
  maintained solutions keep their ordinary project lifecycle and ownership.
  AIOS now exposes 25 skills from the same native source.
- Broaden Create Project to 3.0.0: establish a useful workspace, context and
  simple structure for software, content, learning or business work. Git,
  GitHub and repository templates are optional; sidebar controls are not required.
- Keep verified APT acquisition, transfer/recovery and software document
  criteria in the conditional repository-seed reference. Existing work is
  maintained in place. Project Foundation 1.1.1 addresses engineering readiness,
  separate from workspace creation and an independently selected execution host.
- Preserve Software & Defence Factory as a separate method and work environment.
  AIOS can support software work directly; choosing Factory grants no shared
  credentials or automatic execution authority. No hooks are installed or enabled.
- Advance AIOS routing to 2.4.1 and Setup's retired-method map to 1.0.2.

## 0.16.0 — 2026-10-01

- Add Clarify 1.0.0 as an independently selectable explanation method in AIOS.
  Use concrete examples and visuals when they improve understanding; ordinary
  explanations stay in the conversation and HTML is no longer compulsory.
- Keep visualization rendering with the available native tools and keep
  Clarify separate from Design. AIOS routing advances to 2.4.0 and exposes
  26 skills from the same source in every native package.
- Retire the active Global Skills acquisition route. Shape Offer and the
  former guardrail implementation remain in the public Global Skills archive;
  neither is included in AIOS. Skills Atlas is also retained as a public archive.

## 0.15.1 — 2026-10-01

- Replace the plugin icon and README banner with the pixel logo, cream
  background and brown ink from onlinesourdough.com.
- Keep the existing skills and installation paths unchanged.

## 0.15.0 — 2026-10-01

- Make Interview 1.1.0 explicitly restate goals and the underlying problem for
  thinking aloud or requested understanding; reuse corrections and ask only
  what changes the next action. Clear work retains its direct path.
- Let Spec 1.2.0 select a small local trial for a material unresolved choice or
  requested alternatives. Design retains visual exploration; UI interaction
  and other workflows need relevant observations. No compulsory prototype,
  editor, schema or parallel agents.
- Update AIOS routing to 2.3.2 and retain bounded positive/negative decision
  probes plus native observations. Package adoption and release remain separate.

## 0.14.1 — 2026-09-26

- Keep Project Foundation independent: remove the external runtime setup route
  and retain application infrastructure, security and delivery responsibilities.
- Share maintained project code standards and design-system ownership with
  Create Project; preserve existing canonical documents and tool-enforced rules.

## 0.14.0 — 2026-09-24

- Add Project Foundation 1.0.0 for repairing MVP/legacy engineering foundations
  and a requested transition to an independent Software and Defence Factory.
  Working setup, meaningful checks, remote compute and non-production delivery
  need real evidence; documents and initialization alone do not prove readiness.
- Share the project/document content contract with Create Project 2.1.0. Preserve
  canonical legacy sources, concise AGENTS guidance, template attribution and
  the distinction between a new seed and a qualified application. Keep documents
  current with the changes they describe.
- Define the application CI profile: required relevant PR checks before merge,
  complete batches every three hours, exact-revision skip evidence, one small
  idle control job and manual full runs. Keep branch, environment and actual
  factory patch/PR handoff responsibilities explicit without adding a controller.
- Advance AIOS routing to 2.3.0 and native package metadata to 25 skills. Owner
  format and existing installations remain independent of project preparation.

## 0.13.0 — 2026-09-22

- Keep AIOS focused on business productivity. Software & Defense Factory remains
  an independent product with its own skills and runtime; no factory dependency,
  additional skill or rename is introduced.
- Clarify shared behavior and bounded refactoring in Write Code 1.0.2, preserving
  repository architecture, caller policies and small-script simplicity.
- Add an optional before/after method owned by Design, with genuine baselines,
  comparable views, selected captures and honest limits. Design and Review
  Design advance to 1.2.0; automation and PR publication stay project-owned.
- Add concrete editing examples to Human Writing 1.1.0 for filler, inflated
  claims, forced contrasts, repetition and hedging, without mechanical bans or
  invented voice. Keep all 24 canonical skill identities and owner formats.
- Require fresh status and rendered-canvas checks in OpenPencil Workbench 1.0.2
  at startup, resume and live handback. Use one Codex built-in browser tab by
  default, preserve recoverable work during diagnosis and avoid a second browser.

## 0.12.0 — 2026-09-21

- Rename `aios-onboard` to `aios-setup` (`AIOS:setup`), preserving home,
  migration, native installation and continuity responsibilities. Update
  explicit callers on adoption; no duplicate alias or owner-format change.
  The new canonical skill identity starts at 1.0.0.
- Add `aios-interview` 1.0.0 for requested exploration and material uncertainty
  at the start of work. Keep clear tasks moving, use one blocking question
  during execution and reuse accepted answers in Setup and Spec. Extract the
  shared question/wait/resume procedure from setup into Interview.
- Organize README around the Agentic Content and Design Systems: context,
  skill chains, project artifacts and optional external workbenches. Cover all
  24 public skills and explain working through Codex's browser, including the
  distinct OpenPencil canvas and limited Diffusion Studio companion.
- Advance AIOS to 2.2.0 and Spec to 1.1.0 for conditional Interview routing;
  patch Check, Maintain Context, Manage Skills and Update for the renamed
  setup references. Update native metadata, package checks and the selected-read
  benchmark without changing its ceilings or historical baseline.

## 0.11.0 — 2026-09-18

- Add a conditional upstream guide for Taste design/style/image skills and Taste
  Code composition references. Keep examples and catalogs with their publishers;
  record selected revisions and continue with native AIOS methods when optional
  sources are unavailable. No new dependencies, installer or automatic updater.
- Connect inspected reference traits to accepted design choices and rendered
  review; make redesign preservation explicit and retain OpenPencil as the
  optional editable companion. Advance design and review-design to 1.1.0.
- Clarify native plugin namespaces and the separate identity of personal skills,
  including caller/registration reconciliation. Advance Manage Skills to 1.0.2.
  Personal skill cleanup is a separate owner-authorized action, never an install
  side effect. Keep the same 23 public skills and owner formats 1 and 2.
- Standardize all 23 skill titles and Codex display names as `AIOS:skill-name`,
  with lowercase hyphenated suffixes and compatible canonical invocation names.
  Apply patch version bumps to the remaining skills for their display changes.

## 0.10.3 — 2026-09-14

- Keep onboarding turns active while an asynchronous question awaits an answer,
  including after independent work finishes. Use permitted interruptible waits;
  a timeout never substitutes for a reply or an explicit skip, pause or cancel.
- Accept answers sent as ordinary messages and preserve context on interruption.
  Do not claim a question form survives turn completion. Advance Onboard and
  Check to 2.0.2 with a pending-answer acceptance scenario; no format change.

## 0.10.2 — 2026-09-14

- Require an available, permitted native question tool during onboarding.
  Respect runtime and mode restrictions, preserve open replies, and keep
  asynchronous questions pending until answered. Explain conversational
  fallback when no tool is usable or its call fails.
- Advance Onboard and Check to 2.0.1 with a matching acceptance scenario.
  The other 21 skills and owner formats are unchanged.

## 0.10.1 — 2026-09-13

- Keep the versioned overview at `docs/aios.md` with the installed plugin.
  Remove the public export scripts, artifact workflow and Resources dependency.
  Advance only the AIOS routing skill to 2.1.1 for the corrected documentation
  route; the other 22 skills retain their versions. No owner-format change.
- Add a tag-triggered GitHub Release workflow. Validate the package, local
  overview, changelog entry and tag version before publishing a prerelease.
- Explain native plugin updates, explicit private owner Sync and independent
  project/System repositories in the README diagram and ownership table.
  Preserve the `aios` installation identity and clarify active-session limits.

## 0.10.0 — source candidate

- Add `write-code` 1.0.0 for code of any size, including scripts, shell snippets,
  SQL, tests and automation. Keep code-quality criteria and proportionate
  verification in one compact method with automatic selection enabled.
- Route AIOS and Build code work through that method; Review applies the same
  criteria read-only. Advance AIOS to 2.1.0, Build to 1.1.0 and Review to 1.2.0;
  unchanged skills retain their versions. No owner-format change.
- Require useful behavioral proof: real-interface checks for UI/UX, meaningful
  regression tests for logic, contract checks for APIs and actual safe invocation
  for scripts. Avoid irrelevant unit tests and unnecessary generated scaffolding.
- Keep one 23-skill native package and update its local, versioned overview.
  Public-site adoption remains separate from source/package delivery.

## 0.9.0 — 2026-09-13

- Bundle a version-labelled overview and a short local documentation route;
  references load only for the selected question.
- Check documentation against the package version and prepare public exports
  with immutable source, version and checksum metadata during CI/release.

- Include design and content as five focused skills with portable helpers,
  preserving source judgment, review, provenance and optional editor routes.
- Use the native app's project and workspace. Remove mandatory AIOS project
  registration; keep Spaces as context and Systems as optional specialists.
- Default working material to project-local design/ and content/ when needed.
  Align the project and system template routes with this model.
- Create neutral owner format 2 without repository registries and retain
  format-1 compatibility. Installation does not migrate owner data.
- Keep one 22-skill source across native packages. Update documentation,
  migration boundaries, version checks and installation rehearsals.


## 0.8.0 — source candidate

- Add the portable Agent Plugins manifest and native Claude Code/Copilot,
  Cursor and Gemini metadata alongside Codex and Pi. All use the same 17 skills.
- Make native installation independent of an owner home or global bridge.
  Owner work reuses its established home or checks the default when none is known.
- Keep installation scoped to the selected app. Remove Pi's ambient-skill
  exclusion from setup defaults; preserve existing explicit configuration.
- Rewrite getting started around native installation, update and removal.
  Distinguish verified CLI behavior from documented and untested routes.
- Advance `aios`, `aios-onboard` and `aios-check` to 1.1.0. Human writing remains
  1.0.1 and applies across prose formats. No owner-data format change.
- Correct Manage Skills' Pi owner-registration reference to preserve ambient
  discovery and existing routes; advance that skill to 1.0.1.

## 0.7.1 — source candidate

- Clarify human-writing's general priority: familiar words, direct sentences
  and easy understanding across prose formats and genres.
- Keep text as short as understanding allows while preserving requested depth,
  necessary explanations, consistent terminology, precision and qualifications.
- Bump only human-writing to `metadata.version: "1.0.1"`; the other 16 skills
  retain their independent versions. No format-specific focus or new workflow.

## 0.7.0 — source candidate

- Simplify shared tracking and Spec bookkeeping while preserving native goal
  rules, acceptance, carried authorization and completion of authorized work.
- Make verification and skill management proportional to the changed boundary;
  preserve format, backup, source identity, recovery and delivery protections.
- Start independent `metadata.version: "1.0.0"` histories for all 17 skills,
  with schema and Git-baseline maintenance checks.
- Bundle `human-writing` as the default for substantive prose, with narrow
  discovery, evidence-preserving edits and no additional approval gate.

This source version is not evidence of release, installation or adoption.
Earlier release history remains in GitHub Releases and Git history.
