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
- Knowledge: Evidence when the store has it. Otherwise its Source or other
  provenance text field, with the label first and the earlier source kept
  unchanged after it, which
  [Manage Data & Context](../../osm-manage-data-context/index.md#keep-the-record-lifecycle)
  does not count as overwriting the original Source. Also set Evidence from to
  the existing agent-work option.
- Other stores: their existing Source or Evidence text field.

Never add a field, change the schema or put the label in the page body. A store
with no provenance text field gets no label, and the run's summary names it.

## Carry forward

Start from the previous run's summary in the runner's history. Its pending items
and every change it said it would make come before new work. Each one is done
and read back this run, or stays pending with its reason in this run's summary.
An unfinished repair to an existing record is also flagged Needs review on that
record, so a run that cannot read the runner's history still selects it. Never
write a run log in Notion to carry it.

## Coverage line

The summary in the runner's history has one coverage line: each store and
source inspected, and each host, source or store that was due but unreachable
or skipped, with the reason. Other hosts capture what they reach with Log at
the source; an unreachable host is named in the line, never guessed.

## Host setup

A host fits Dreaming to its own setup with data, never with a copy of these
rules in a routine or bot instruction. Keep one block in the definition, beside
the recorded sources and write policy:

```text
Dreaming setup: <host>
Runner: <routine or job name>, <schedule>, <model and effort>
Stores: <store>: <database URL or ID>; query <property> since last progress
Stale-owner terms: <old name> -> <current owner>, until <date or event>
Not reached here: <host or source>, captured by Log at its source
```

The routine prompt calls the skill and points to this block; apart from the run
rules Setup places there, it repeats no method. Update the block when the
runner, a store or an owner changes. A stale-owner term leaves once its search
finds nothing left to repair.
