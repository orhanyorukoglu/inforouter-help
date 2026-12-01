---
v9_status: reviewed
help_id: templates.word-and-markdown-templates
---

# Word and Markdown templates

A Word template is a Word document with fields in it. When you create a document from one, infoRouter asks you for the fields in a window, adds your answers to the template and saves the result as a new Word document (.docx).

A Markdown template is filled in on its own fill-in screen (see [Filling in a Markdown template](filling-in-a-form.md)). From there, or from the editor, you can also save a Markdown document as a Word document with **Save as Word**.

To choose a template, see [Templates](overview.md).

## Create a document from a Word template

1. Open the folder the new document should go in, click **New** and choose **From template**. Or click **New from template** on Home and choose the folder.
2. Pick a Word template and click **Use template**.
3. The **New document using a Word template** window opens. It names the folder the document will be saved in.
4. In **Document name**, keep the suggested name (the template's) or type another. The **.docx** extension is added for you.
5. Fill in the fields under **Template fields**. Anything you leave blank stays empty in the document.
6. Click **Save**.

infoRouter saves the new document in the folder, opens the folder and shows the document in the viewer.

<!-- screenshot: word-template-form | The "New document using a Word template" window for a letter template: Document name with the .docx box, a few Template fields filled in, including an address group -->

!!! note "When the template cannot be used"
    - **Select a folder first.** A Word template always needs a folder to save into.
    - If the folder does not accept Word documents, the template list says so and the window does not open.

### The fields

The template decides which fields you see and what kind they are:

| Field | How you fill it in |
|---|---|
| Text | A one-line box. Some fields limit how much you can type. |
| Longer text, such as a letter's body | A larger box. You can drag its corner to make it taller. |
| Date | A date picker. Where the template puts today's date, the field is called **Date** and starts on today. |
| Number | A box for a number. Type it with a dot for decimals and no thousands separator, such as 1234.5. The template prints it in its own format. |
| A list of choices | A drop-down list. |
| Yes or no | A switch. |

Fields that belong together are kept together. A first and last name sit side by side, and the parts of an address (street, city, state, postal code, country) are grouped in a box of their own.

Every field is required unless its label says **(optional)**.

If the template has no fields, the window says **This template has no fields to fill in.** You can still save the document.

### If Save is refused

The reason appears under the fields, in red:

- **Fill in** followed by the names of required fields you left empty.
- **Enter** followed by field names, **as a number, with a dot for decimals and no thousands separator (1234.5).**
- **A document named "…" already exists in this folder. Enter a different name.**
- A document name infoRouter does not accept, with the reason.

Correct it and click **Save** again.

### The saved document

The new document is an ordinary Word document. It keeps the text it was saved with: later changes to the template do not change it.

## Save a Markdown document as a Word document

**Save as Word** turns the Markdown on screen into a Word document and saves it, as a new document, in the same folder. You find it:

- on the fill-in screen of a Markdown template, and
- in the editor, while you edit a Markdown document.

1. Click **Save as Word**.
    On the fill-in screen, every required field must be filled in first. If one is empty, you are taken to it.
2. In the **Save as Word** window, check **Name of the Word document**. It starts with the Markdown's name (or the title you typed) ending in **.docx**.
3. Under **The Markdown**, choose what happens to the Markdown itself (see below).
4. Click **Save as Word**.

infoRouter confirms **Saved "…" as a Word document in this folder.**

<!-- screenshot: save-as-word | The "Save as Word" window from the editor: Name of the Word document filled in, The Markdown choices with one selected -->

### What happens to the Markdown

The choices depend on where you are.

**On a fill-in screen, or for a new Markdown document not yet saved:**

| Choice | What it does |
|---|---|
| **Discard the Markdown** (the default) | Close it unsaved. Only the Word document is kept. infoRouter opens the folder with the Word document in the viewer. |
| **Create the Markdown document too** (fill-in screen) or **Save the Markdown too** (editor) | Keep it as a Markdown document beside the Word document. You go on to save it as usual. |

**For a Markdown document you have checked out to edit:**

| Choice | What it does |
|---|---|
| **Check in my changes** | Save what is on screen as a new version of the Markdown. The default when you have unsaved changes. |
| **Leave it as it was** | Check it in unchanged. Edits since the last save are not kept. The default when nothing has changed. |

If the Word document is saved but the Markdown cannot be checked in or released, infoRouter says so with the reason, and you stay in the editor to finish it yourself.

### If Save as Word is refused

The message appears under the name:

- **Enter a name for the Word document.**
- **A document named "…" already exists in this folder. Enter a different name.**
- A name that is too long, or the reason the server gave for refusing the upload.

Nothing is saved until the name is accepted.

## See also

- [Templates](overview.md)
- [Filling in a Markdown template](filling-in-a-form.md)
- [Responding to a document](../documents/respond.md)
- [Editing documents](../documents/editing.md)
- [Creating documents](../documents/creating.md)
