# Dreaming coverage, placement and carry-forward

Use this in every Dreaming run. It widens what a run inspects, not what it
rewrites: no whole-home sweep, and the run budget still applies.

## Stores

Cover every store in the home that the write policy covers, not only Memory and
Knowledge: Skills, Content, operational collections such as Tasks and Projects
that are descendants of the home, and maintained control records such as the
definition and the maintenance or progress state. In each store, select records
created or changed since the last verified progress. Also select the control
records that describe a job, schedule, owner or route that this run's evidence
shows has changed.

## Placement

One fact has one owner. For each selected record, search the other covered
stores for the same fact by its key terms.

- A copy of a fact owned elsewhere becomes a link to the owning record. Keep
  unique evidence in the owner.
- A standing rule, decision or business fact found in a Task or Content record
  belongs in Memory or Knowledge. Curate it there and link it from the task or
  content. A change to the task's status or commitment is a proposal for its
  owner, as [Operational collections](../../osm-data-context/references/architecture.md#operational-collections)
  requires.
- A reference note in Skills that holds no method is flagged for the Skills
  owner named under Curate, with Knowledge as the proposed home. Dreaming does
  not move Skills records itself.

## Stale owners

When a decision or the run's own evidence changes an owner, job, schedule, tool
or bot, search the covered stores for records that still name the old one,
including Skills, cadences and maintenance state. Repair them in place when
the write policy allows, otherwise flag them. Search by those names; never read
every record to find them.

## Provenance label

Write the `OSM Dreaming YYYY-MM-DD:` label, followed by the real source, in the
store's existing provenance text field:

- Memory: Evidence.
- Knowledge: Evidence when the store has it. Otherwise a text Source field, as
  `OSM Dreaming YYYY-MM-DD: <evidence> | <original Source>`: the label and the
  evidence reference first, the original Source unchanged after ` | `, which
  [Manage Data & Context](../../osm-manage-data-context/index.md#keep-the-record-lifecycle)
  does not count as overwriting it. A later run replaces the earlier
  `OSM Dreaming` label and evidence before ` | `; labels never stack. Also set
  Evidence from to the existing agent-work option.
- Other stores: their existing Evidence text field, otherwise a text Source
  field in the same form.

A hygiene-only repair (title, Summary, link or navigation) writes the label only
to an existing Evidence field. It never writes Source, because the Readability
rule that hygiene never bumps Revised, Source or Source date wins over the
label. Never add a field, change the schema or put the label in the page body.
A store with no provenance text field, or only a URL-typed Source, gets no
label, and the run's summary names it.

## Carry forward

Start from the previous run's summary in the runner's history. Its pending items
and every change it said it would make come before new work. Each one is done
and read back this run, or stays pending with its reason in this run's summary.
An unfinished repair to an existing record is also flagged Needs review on that
record, so a run that cannot read the runner's history still selects it. Never
write a run log in Notion to carry it.

## Coverage line

The summary in the runner's history has one coverage line. For each store and
source inspected it gives the query or filter used, the records it returned,
the pages opened and the selected records not opened. Records not opened before
the budget ends are counted there and stay pending for the next run's first
step. A store with no query, or records returned but none opened, was not
inspected. The line also names each host, source or store that was due but
unreachable or skipped, with the reason. Other hosts capture what they reach with Log at
the source; an unreachable host is named in the line, never guessed.

## Host setup

A host fits Dreaming to its own setup with data, never with a copy of these
rules in a routine or bot instruction. Keep one block per host in the
definition, beside the recorded sources and write policy:

```text
Dreaming setup: <host>
Runner: <routine or job name>
Stores: <store>: <database URL or ID>; query <property> since last progress
Stale-owner terms: <old name> -> <current owner>, until <date or event>
Not reached here: <host or source>, captured by Log at its source
```

The runner keeps the schedule, model and effort; the block only names it. Each
run reads the block at Start and queries the stores it lists. A host with no
block yet, such as one just upgraded, still gets a run: it covers the stores in
[Stores](#stores) and names the missing block in its summary. The routine
prompt calls the skill and points to this block; apart from the run rules
already in the prompt, it repeats no method.

The owner, or whoever sets up the host, creates the block and updates it when
the runner, a store or an owner changes. A run edits the block only as a
control-record repair the write policy allows, through Manage Data & Context
with readback: it removes a stale-owner term once that term's search finds
nothing left to repair, or once its end date or event has passed. Without that
permission the run proposes the edit in its summary.
