# OSM:skill-creator

Creates, fixes, reviews and retires skills: use it when a method should become a
skill, an existing skill needs a change, a set of skills needs a review, or a
skill should be replaced or removed.

## Purpose

Turn a documented method into a skill that gives the same process and the
wanted output every time. A native skill creator may still package and
validate; these rules apply to the text either way. Placement and authority
follow the [owner skill lifecycle](references/owner-skills.md) and the
[Notion skill lifecycle](references/notion-skills.md); finding, installing,
updating or rolling back a capability follows
[acquisition](references/acquisition.md). Shared OSM skills stay in the plugin
and project skills stay with their project.

## Format

- **Name:** short, lowercase with hyphens, says what the skill does.
- **Description:** what the skill does and when to use it, in the third person,
  so a model can pick it without opening the body.
- **Body:** generic steps and the output they produce. Keep frontmatter fields
  you did not write.

## Rules

1. The recipe is generic; concrete details belong to the routine or task.
2. Link data and context to the page that owns them; never copy them.
3. Search for an existing skill first and extend it rather than add a new one.
4. When a multi-step task recurs, save it as a skill within the owner's write
   policy and say so afterwards.
5. Fix a skill by overwriting the same skill; never make a duplicate.
6. Mark an outdated skill Superseded with a link to its replacement; trash it
   only under the owner's retention rule, never without confirmation.
7. Plugin and platform skills are read-only.
8. Keep it short: write only what the agent does not know, prune sentence by
   sentence, and move detail to child pages one level deep.
9. No sediment: no status, history, dates or "replaces X" notes.
10. The chain points down: name only the skills this skill calls or hands off
    to, never the workflow it belongs to.
11. Write rules out in the text, not as "Example: <link to a record>".
12. A skill for one agent is marked with the store's agent type (such as Bot)
    and holds its own child pages; a reusable skill stays at the root of the
    store and is linked through its existing relation (such as Used by).
13. The skill body stays under 8192 bytes.
14. Cut no-op lines the agent would follow anyway; end with a check of the
    output, and test a new or changed skill on 2-3 real tasks before calling it
    done.

## Use

Call a skill by name, for example `/name`. A routine refers to it by name, such
as `@name`, and never copies it. A skill is shared with every agent or with one.

To review an existing skill, read it against the same rules and return short
findings per skill: the rule number, the passage and the fix. A skill with no
findings is clean. A review changes nothing unless the owner's write policy or
approval covers the fix.
