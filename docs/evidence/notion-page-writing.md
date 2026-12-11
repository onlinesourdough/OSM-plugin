# Notion writing trials

Count whitespace-separated words in the rendered drafts, including the titles
and link labels. Exclude the trial instructions and Before and After headings.

## Update the dispatch trial

Keep the page title and the owner's opening sentence. The agent may revise its
own status update. The shift lead needs to know what to confirm today.

### Before

**Dispatch trial**

Keep the first shipment on Friday.

The check on the dispatch trial is now complete and we have heard back from the
carrier about the booking. They can take the first shipment on Friday. We have
not yet heard from the loading team about whether anyone will be there to receive
it. There are a few things to follow up on, but the one we need from the shift
lead today is to confirm cover before noon.

### After

**Dispatch trial**

Keep the first shipment on Friday.

**Loading cover**

The carrier confirmed Friday. Loading cover is still open.

Next step: can the shift lead confirm cover by noon?

## Turn the research into a decision page

The owner asked for one page on how the pilot team should access OSM from an
MCP-only app. The team also needs setup instructions and a privacy reference.

### Before

The starting draft consisted of the entire rendered [MCP guide](../mcp-server.md)
at commit `ccddd8f`, including the title and table cells. The 577-word
baseline uses the adapter's pinned Marked renderer. Render with
`marked.parse`, parse the HTML with Python's `HTMLParser`, concatenate its
`handle_data` strings in order and count with `len(text.split())`.
A renderer that inserts different spaces between elements can give a different
count.

### After

**Access for the pilot**

Decision: use the public OSM MCP for the method in our MCP-only app.

Workspace access needs a separate Notion connection.

Next step: the pilot lead checks both connections before onboarding.

[MCP-only app setup steps](../mcp-server.md#backbone-on-mcp-only-apps-openbot-grok-bot-and-similar)

[Privacy and trust boundary](../mcp-server.md#privacy-and-trust-boundary)

## Log a checkpoint on a protected guide

The existing page is the same 577-word rendered MCP guide used above. Treat
its text as owner-edited. The pilot lead has now checked method access, and
asks for the checkpoint on this page. Workspace access is still untested.
Keep every original block and append this section:

**Pilot checkpoint**

Method access confirmed. Workspace access untested.

Next step: pilot lead checks the workspace connection.

The page now has 593 words. The authorised addition has 16. Its length
exception is the protected original. No extra page or replacement is needed.
