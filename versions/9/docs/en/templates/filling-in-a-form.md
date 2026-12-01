---
v9_status: reviewed
help_id: templates.filling-in-a-form
---

# Filling in a Markdown template

A Markdown template is a letter or form with blanks in it. When you create a document from one, infoRouter opens the fill-in screen: a short form on the left, and on the right a preview of the document taking shape as you type.

To choose a template, see [Templates](overview.md). Word templates are filled in a dialog instead, and HTML forms open in the editor: see [Word and Markdown templates](word-and-markdown-templates.md).

<!-- screenshot: template-fill-screen | The fill-in screen for a Markdown letter template: form with a few fields filled on the left, the Preview card with highlighted values on the right -->

## Open the fill-in screen

1. Go to the folder where the new document should go.
2. Choose **New** > **From template**. From Home, use **New from template**.
3. Pick a Markdown template and click **Use template**.

The bar at the top shows the template's name and, after an arrow, the folder the new document is created in.

## Fill in the form

The form lists the template's fields. Each field is one of these:

| Field | What you enter |
|---|---|
| Text | A single line. |
| Long text | Several lines or paragraphs. |
| Date | A date, from the date picker. |
| Choice | One of the template's options, from a list that starts at **Choose…**. |

Some fields already have a value when the screen opens, such as today's date or your own name. You can change them.

A field marked with an asterisk (**\***) is required. A line of grey text under a field is the template author's hint.

Some templates show or hide fields depending on your earlier answers. A hidden field keeps what you typed in it, in case it comes back.

### Passages to write

Some templates also ask you to write whole passages, such as the body of a reply. These appear at the end of the form, under the author's question. They are optional: leave one blank and it stays highlighted in the document, for you to write in the editor.

### The preview

The **Preview** card shows the finished document. Every value you entered is highlighted where it lands. Click a highlight to jump to its field. When you click into a field, the preview scrolls to its highlight.

### The status line

The line under the form tells you what is left:

- **1 required field to fill.** (or more): you cannot create the document yet.
- **2 fields are blank and will stay highlighted in the document.**: optional fields you left empty.
- **All fields filled.**
- **1 passage is still to write — here, or in the editor.**: a passage you have not written yet.

If the template has a mistake in it, a note says how many setup issues it has. Its author can see them by opening the template in the Markdown editor.

## Create the document

When you are done, choose one of the buttons at the top right:

- **Create document** saves the document in the folder straight away.
- **Continue in editor** opens the filled-in document, not yet saved, in the Markdown editor, so you can keep writing. When the template still has passages to write, this is the main button.
- **Save as Word** saves a Word copy of the document. See [Word and Markdown templates](word-and-markdown-templates.md).
- **Cancel** goes back without creating anything.

If a required field is empty when you click **Create document**, **Continue in editor** or **Save as Word**, the field says **Required** and you are taken to it.

To create the document:

1. Click **Create document**.
2. In the **Document metadata** window, check the **Name**. infoRouter suggests one from the template, usually its title and today's date.
3. Fill in any other properties you want, such as **Description**, **Keywords** or **Document type**.
4. Click **Save**.

The document is saved as a Markdown file in the folder, and the folder opens with it in view. If a document with that name already exists there, the window stays open so you can choose another name.

## Leaving before you create it

Your answers are not saved anywhere until you create the document. If you have typed anything and try to leave the screen, infoRouter asks whether to create the document first:

- **Save** creates it, through the **Document metadata** window, then continues.
- **Discard** leaves and throws your answers away.
- **Keep editing** stays on the screen.

## Answering a document

When you use **Respond** to answer a document with a Markdown template, the same screen opens, with a few differences:

- A box at the top of the form names the document you are responding to, and how many fields were filled in from its custom properties. Those fields are marked **From the letter**. Fields still empty are listed under **Left for you to fill in**.
- **Change folder…** lets you save the response in another folder.
- **Save as Word** is not offered.

See [Responding to a document](../documents/respond.md).

## See also

- [Templates](overview.md)
- [Word and Markdown templates](word-and-markdown-templates.md)
- [Editing documents](../documents/editing.md)
- [Responding to a document](../documents/respond.md)
