---
v9_status: reviewed
help_id: templates.overview
---

# Templates

A template is a ready-made document you start from. You pick one, fill in its fields, and infoRouter saves the result as a new document in the folder you chose.

## Kinds of template

infoRouter has three kinds of template. The file type tells them apart, and the template list shows the kind beside each one.

| Kind | File | How you fill it in | The new document is |
|---|---|---|---|
| **Form** | An HTML form (.htm, .html) | In the form editor. See [Filling in a form](filling-in-a-form.md). | An HTML document (.html) |
| **Word** | A Word document (.docx) | In a window that lists the template's fields. See [Word and Markdown templates](word-and-markdown-templates.md). | A Word document (.docx) |
| **Markdown** | A Markdown document (.md) | On a fill-in screen. See [Word and Markdown templates](word-and-markdown-templates.md). | A Markdown document (.md) |

## Where templates are kept

All templates live in one library, **Form Templates**. Inside it, templates are grouped in folders by purpose, and one folder can hold all three kinds. Folder security decides which templates you see.

Any HTML form, Word (.docx) or Markdown (.md) document saved in the **Form Templates** library becomes a template. To set up templates, see [Form templates](../admin/form-templates.md).

## Create a document from a template

1. Start in one of two places:
    - **In the library.** Open the folder the new document should go in, click **New** and choose **From template**.
    - **On Home.** Click **New from template**, then choose the folder in the **Create the document in** window.
2. The **New from template** window opens. Its subtitle names the folder the document will be created in.
3. Find the template. Click a folder to open it, and use the path above the list to go back up. Type in **Filter templates** to narrow the list on screen.
4. Click the template to highlight it, then click **Use template**. You can also double-click it, or press Enter on the highlighted row.
5. Fill in the template, then save. What you see next depends on the kind (see the table above).

<!-- screenshot: template-picker | The New from template window inside a category folder of the Form Templates library, with a Form, a Word and a Markdown template listed and one highlighted -->

**From template** is greyed out when you can't add documents to the folder, or when the folder accepts none of the file types a template saves as. Point at it to see why.

### Templates you can't pick

Some rows in the list can't be chosen. The reason is shown under the name:

- A file that is not an HTML form, Word (.docx) or Markdown (.md) document can't be used as a template.
- If the folder does not accept the file type the template would save as, the window stays open and says which types the folder takes. Pick another template or another folder.
- A Word or Markdown template needs a destination folder. If none is chosen, the window asks you to **Select a folder first.**

### If no templates are listed

- **No templates here yet.** The folder you are in has no templates.
- **Couldn't load the templates.** The **Form Templates** library could not be read. If it does not exist yet, an administrator can create it and add templates to it.

## Answer a document with a template

You can also use a Word or Markdown template to reply to a document you received. Select the document and choose **Respond**. See [Respond to a document](../documents/respond.md).

## See also

- [Filling in a form](filling-in-a-form.md)
- [Word and Markdown templates](word-and-markdown-templates.md)
- [Creating documents](../documents/creating.md)
- [Form templates](../admin/form-templates.md)
