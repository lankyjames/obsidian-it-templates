# Requirements and setup

## Plugins

| Plugin | Required | Used for |
|---|---|---|
| [Templater](https://github.com/SilentVoid13/Templater) | Yes | `<% tp.date.now(...) %>` dates and `<% tp.file.title %>` headings when a note is created from a template. |
| [Dataview](https://github.com/blacksmithgu/obsidian-dataview) | Yes | The `dataview` code blocks (task roll-ups, linked notes, team membership) and the inline `` `=this.status` `` fields. |
| [Tasks](https://github.com/obsidian-tasks-group/obsidian-tasks) | No | Convenient entry of due dates (`📅 2026-05-01`) and completion dates (`✅ ...`). Dataview reads these emoji dates on its own, so the queries work without Tasks. |

Install them from **Settings > Community plugins > Browse**, then enable them.

The templates do **not** use Obsidian's core *Templates* plugin. Its
`{{title}}` and `{{date}}` placeholders are not processed by Templater, and the
two plugins should not be pointed at the same folder.

## Dataview settings

In **Settings > Dataview**:

- **Enable inline queries**: on (needed for `` `=this.status` `` lines).
- **Enable JavaScript queries**: not needed; leave it off.
- **Automatic task completion tracking**: optional. When on, Dataview adds a
  `✅ YYYY-MM-DD` completion date when you tick a task inside a query result,
  which the "Completed" query sorts by.

## Templater settings

In **Settings > Templater**:

1. **Template folder location**: the folder you copied the templates into,
   for example `templates`.
2. Optional: **Folder templates**. Map `Projects` to `templates/Project.md`,
   `Tools` to `templates/Tool.md` and `Teams` to `templates/Team.md`, and enable
   **Trigger Templater on new file creation**. New notes in those folders are
   then filled in automatically.

Otherwise create a note and run **Templater: Insert template** from the
command palette.

## Installing the templates

1. Copy the `templates/` folder from this repository into your vault.
2. Configure Templater as above.
3. Create a note, insert a template, and fill in the front matter.

To try everything first, open `examples/vault` as a separate vault
(**Open another vault > Open folder as vault**), install the two plugins
there, and browse the example notes.

## Compatibility

The queries use standard Dataview Query Language (DQL) functions only:
`any`, `flat`, `list`, `map`, `lower`, `contains`, `typeof`. They were written
for current Obsidian and Dataview releases. See the README for testing status.
