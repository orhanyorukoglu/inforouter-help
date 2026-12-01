---
v9_status: reviewed
help_id: admin.form-templates
---

# Form templates

A form template is the form a document is filled in from. People choose it in the Document Library, fill it in, and infoRouter saves their answers as a new document (see [Filling in a form](../templates/filling-in-a-form.md)). You design form templates in the Control Panel, on the **Form Designer** page.

You need to be a system administrator: the built-in administrator or a member of the Administrators group.

!!! note "Not open yet in this release"
    In this release **Form Designer** shows in the Control Panel sidebar marked **Soon**, and the page cannot be opened yet. This page describes it as it will work once it is turned on.

Each template is an HTML document (`.htm`) in the **Form Templates** library. The Form Designer builds that HTML for you, so you don't have to write it by hand. Each save adds a new version of the template document.

## The template list

**Form Designer** lists every template in the category folders of the Form Templates library, with its **Template Name**, **Folder**, **Size**, **Created** and **Modified** dates and **Owner**. A template that someone else has checked out shows a **Checked out by** *name* pill, because saving a template checks it out. Click a column heading to sort. Type in **Search templates…** to filter the list by name.

Each row's actions menu offers:

- **Preview**: shows the template as it renders, in the **Template preview** window.
- **Edit**: opens the template in the designer.
- **Download**: saves the template's HTML file to your computer.
- **Delete**: removes the template. Confirm with **Delete template**. It goes to the recycle bin, where it can be restored.

## Create or edit a template

1. On **Form Designer**, click **Create template**, or choose **Edit** from a template's actions menu.
2. Type the form's title at the top of the canvas (**Untitled form**). A new template takes its file name from the title.
3. Add blocks: questions for people to answer, and text and layout around them (see below).
4. Click **Form settings** to choose the document type, workflow and other settings for the whole form.
5. Click **Preview** to check how the form looks.
6. Click **Save template** (for a new template) or **Save changes**.

The top bar shows whether the template has **Unsaved changes** or is **Saved**. Use **Undo** and **Redo** (or Ctrl+Z / Cmd+Z, and Shift with it to redo) to step through your changes. If you leave with unsaved changes, infoRouter asks **Leave without saving?** first.

<!-- screenshot: admin-form-designer | Form Designer with a two-section template on the canvas, a question selected, and the Block Settings tab open on the right -->

### Sections

The form is made of sections, each shown as a card with its own name. Click **Add a section** to add one, and click a section's name to rename it. You can drag a section to move it. When you delete a section that still has blocks in it, infoRouter asks first, and its blocks move into the neighbouring section.

### Add blocks

The panel on the right has two tabs: **Add Block** and **Block Settings**.

On **Add Block**, click a block type to add it. It goes below the selected block, or at the end of the form if nothing is selected. You can also hover a block and click the **+** beside it, or type **/** in an empty block to change its type.

| Block | Group | What it is |
|---|---|---|
| **Short answer** | Questions | One line of text |
| **Long answer** | Questions | A paragraph of text |
| **Number** | Questions | Digits, with an optional range |
| **Email** | Questions | An email address, format checked |
| **Phone** | Questions | A telephone number |
| **Date** | Questions | A calendar date |
| **Dropdown** | Questions | Pick one from a list |
| **Multiple choice** | Questions | Pick one, all options shown |
| **Checkboxes** | Questions | Pick any number of options |
| **Yes / no** | Questions | A two-way choice |
| **Heading** | Layout | A title within a section |
| **Text** | Layout | Explanatory copy for the person filling in the form |
| **Divider** | Layout | A horizontal rule |
| **Spacer** | Layout | Vertical space |

**From a property set** adds a whole property set at once. Pick a set and click **Add its fields as blocks**. infoRouter adds one block per property, in a section of its own, each already bound to its property. A drop-down, list or radio-button property becomes a **Dropdown** with the property's values, a date becomes a **Date**, and the property's required setting is kept. Repeat for as many sets as the form needs.

You can type a question's label and its options straight on the canvas. In a list of options, Enter adds one and Backspace on an empty row removes it.

### Block settings

Select a block to see its settings on the **Block Settings** tab. Which settings appear depends on the block.

| Setting | What it does |
|---|---|
| **Label** | The question people answer. Required for every question. |
| **Text** | The words of a heading or text block. |
| **Type** | Changes the block to another type. |
| **Section** | Moves the block to another section. |
| **Level** | For a heading: **Heading 1**, **Heading 2** or **Heading 3**. |
| **Field name (API)** | The name the answer is saved under when the form is submitted. It is case-sensitive; keep it short and without special characters. It follows the label until you change it yourself. |
| **Placeholder** | Hint text shown in an empty field. |
| **Minimum**, **Maximum** | For a number: the range it must fall in. |
| **Half width (pairs with next field)** | Puts this field and the next one side by side. |
| **Required field** | The form can't be submitted without an answer. |
| **Options (one per line)** | The choices of a dropdown, multiple choice or checkboxes block. |
| **Replicate to** | Copies the answer into a field of a property set on the submitted document, so it can be searched and reported on like any other property. Pick the property set, then the property. |
| **Visible** | For text and layout blocks: **Everywhere**, **Only while filling in**, or **Only in the rendered document**. |

When a choice block is bound to a property that has its own list of values, **Use the options from this property's list** copies those values into the block.

!!! warning "Checkboxes and properties"
    Checkboxes post one value per tick. Bind a checkboxes block to a property only where a single choice is expected: how infoRouter copies several values into one property has not been confirmed.

### Text that appears in only one place

infoRouter shows a filled-in form twice: as the page people type into, and as the rendered document. Use a text block's **Visible** setting for text that belongs in only one of them, for example instructions for whoever fills the form in (**Only while filling in**) or a letterhead for the printed copy (**Only in the rendered document**). On the canvas these blocks are marked **Form only** or **Print only**. Questions always appear in both.

## Form settings

Click **Form settings** in the top bar. These settings apply to the whole template, whichever block is selected.

| Setting | What it does |
|---|---|
| **Title** | The form's title. A new template takes its file name from it. |
| **Submit button label** | The text of the form's submit button. Optional; **Submit** if left empty. |
| **Document type** | The document type the submitted document is filed as. If the type requires a property set, the set's fields are offered on the form when you pick it. |
| **Workflow** | The workflow infoRouter starts on the submitted document. The list shows every workflow on the server and marks inactive ones; an inactive workflow does not start. When you pick one, its active folder is shown, and the folder it moves documents to on completion. |
| **Render with (path to renderer)** | Optional. The infoRouter path of a render template, for example `\Renderers\My Template.docx`. |

The document type and workflow are posted with the form as hidden values. Nothing about them shows on the form itself. Blocks bind to properties independently of the document type: a form may draw on several property sets, whichever type it is filed as.

If a template names a document type or workflow that is no longer defined on the server, the setting says so. Pick another, or recreate it under [Document Types](document-types.md) or [Workflows](workflow-definitions.md).

## Validation

### When you save

Before saving, infoRouter checks the whole template and lists every problem at once in a window (for example **3 problems to fix before saving**). The template is not saved until they are fixed. Click **Show me** beside a problem to go to that block. It reports:

- a template with no title, or with no fields;
- a question with no label, or no field name;
- two fields with the same field name, or a field with the same name as a hidden value in the template (only one of the answers would be kept);
- a **Replicate to** binding infoRouter doesn't understand, one into a property set that is not on this server, or one into a property that is no longer in its set.

Saving a new template whose name is already taken asks **Replace existing template?** first. To keep both, cancel and change the title.

### When someone fills in the form

The designer writes the checks into the form itself. When someone submits it, the form checks that:

- every **Required field** has an answer (for multiple choice, checkboxes and yes / no, at least one option is chosen);
- an **Email** answer looks like an email address;
- a **Number** answer is a number within its **Minimum** and **Maximum**.

If any check fails, a message lists the fields to correct and the form is not submitted.

A **Date** question starts with today's date, unless its label or field name mentions "birth" or "DOB".

## Edit the HTML directly

Click **HTML** to see the template's HTML source and edit it by hand. When you close the HTML view, your edits are applied to the canvas. If you save while the HTML view is open with your own edits, your HTML is saved as it is, without the checks infoRouter runs when you save.

Templates that were not made in the designer, such as the ones that ship with infoRouter, can be opened too. Saving one from the canvas replaces its HTML with HTML the designer generates, so any custom markup or scripting it had is dropped. infoRouter asks **Rewrite this template in the designer format?** before it does. To keep custom markup, edit the template in the HTML view instead.

## See also

- [Form templates in the Document Library](../templates/overview.md)
- [Filling in a form](../templates/filling-in-a-form.md)
- [Property sets](property-sets.md)
- [Document types](document-types.md)
- [Workflow definitions](workflow-definitions.md)
