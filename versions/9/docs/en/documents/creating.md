---
v9_status: reviewed
help_id: documents.creating
---

# Creating documents

You can write a new document in infoRouter itself, or start one from a template. To add a file you already have, upload it instead (see [Uploading documents](uploading.md)).

The **New** menu of the open folder has three ways to create a document:

| Item | Shortcut | What you get |
|---|---|---|
| **Markdown document** | ++shift+x++ | A Markdown (.md) document, written with a live preview beside it. |
| **HTML document** | ++shift+h++ | An HTML document, written in a formatting editor. |
| **From template** | ++shift+t++ | A document started from a form, Word or Markdown template. |

<!-- screenshot: new-menu | The library with a folder open and the New menu expanded, showing Markdown document, HTML document and From template -->

On a phone, these three items are not available.

## Before you start

You need the right to add documents to the folder. If you can't add one, the item is greyed out and the reason shows when you point at it. The reasons include:

- The folder is cut off. Nothing new can be added to it.
- The folder's rules don't allow new documents.
- The folder allows only certain file types, and the new document's type is not one of them. A Markdown document is saved as .md, an HTML document as .html.
- You don't have the right to add documents there.

When nothing at all can be added to the folder, the **New** button itself is greyed out.

## Create a Markdown document

1. Open the folder.
2. Choose **New › Markdown document** (++shift+x++).
3. Type in the **Markdown editor** on the left. The preview on the right shows how the document will look.
4. Click **Save**.
5. In **Document metadata**, enter the **Name** and any other details (see [Naming and details](#naming-and-details)), then click **Save**.

On an empty editor, **Insert starter layout** adds a title, a subtitle and a paragraph to type over. **Reset** takes out the placeholder text you have not replaced.

**Save as Word** saves what is on screen as a Word document in the same folder.

<!-- screenshot: markdown-editor | A new Markdown document: the Markdown editor on the left with a few headings and a list, the preview on the right -->

## Create an HTML document

1. Open the folder.
2. Choose **New › HTML document** (++shift+h++).
3. Write the document. The toolbar has headings, **Bold**, **Italic**, **Underline**, **Strikethrough**, **Link**, **Highlight**, **Text color**, **Alignment**, **Bulleted list**, **Numbered list**, **Quote**, **Code block**, **Insert table** and **Insert image**, with **Undo** and **Redo**.
4. Click **Save**.
5. In **Document metadata**, enter the **Name** and any other details, then click **Save**.

## Naming and details

When you save a new Markdown or HTML document, the **Document metadata** window opens. **Name** is the only field you must fill in. You don't need to type the extension: infoRouter adds .md or .html for you.

The other fields are the same as when you upload a file: **Description**, **Version comment**, **Update instructions**, **Keywords**, **Author**, **Source**, **Language**, **Importance**, **Document type**, and the completion status (**Mark document as complete**). See [Uploading documents](uploading.md) for what each one is.

Click **Next** to set the document's security before you save, or **Save** to create the document now.

If the folder already has a document with that name, infoRouter says so and the window stays open, so you can enter a different name.

Once the document is created, you return to the folder with the new document in view.

**Cancel** at the top of the editor leaves without creating anything. If you leave the editor with unsaved changes, infoRouter asks whether to save them first.

## Create a document from a template

Templates are kept in a library named **Form Templates**. There are three kinds: **Form** (HTML forms), **Word** (.docx) and **Markdown** (.md).

1. Open the folder where the new document should go.
2. Choose **New › From template** (++shift+t++).
3. In **New from template**, open the folders to find the template, or type in **Filter templates**. Each template shows its kind.
4. Click the template, then click **Use template**. You can also double-click it.

What happens next depends on the kind:

- **Form**: the form opens in the editor. Fill it in and submit it with the form's own button. The **Document metadata** window then opens, as for a new document.
- **Word**: **New document using a Word template** opens with the template's fields. Fill them in and click **Save**. infoRouter puts your values into the template and saves the result as a new Word document in the folder, then opens it. Fields you leave blank stay empty.
- **Markdown**: a fill-in screen opens. **Create document** opens **Document metadata**, with the name the template suggests, and saves it as a Markdown document in the folder. **Continue in editor** opens the filled-in text in the Markdown editor, so you can change it before you save. **Save as Word** saves it as a Word document, and asks whether to keep the Markdown too.

If the folder can't take the kind of document a template creates, the picker says why and stays open, so you can choose another.

If no templates are listed, the **Form Templates** library is empty or doesn't exist yet. Ask your administrator.

<!-- screenshot: template-picker | The New from template window with a folder of templates open and one template highlighted, its kind shown on the right -->

For more about each kind of template, see [Templates](../templates/overview.md), [Filling in a form](../templates/filling-in-a-form.md) and [Word and Markdown templates](../templates/word-and-markdown-templates.md).

## From the Home page

The **Common actions** card on the Home page has **New Markdown document** and **New from template**. Both ask for the folder first: pick it and click **Continue**. They then work as above.

## Other things the New menu creates

- **Upload**, **Paste from clipboard** and **Zip upload**: see [Uploading documents](uploading.md).
- **URL** and **Shortcut**: see [Shortcuts and URLs](shortcuts-and-urls.md).
- **Folder**: see [Folders](../library/folders.md).

## See also

- [Editing documents](editing.md)
- [Uploading documents](uploading.md)
- [Templates](../templates/overview.md)
