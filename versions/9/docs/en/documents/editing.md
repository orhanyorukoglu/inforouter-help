---
v9_status: reviewed
help_id: documents.editing
---

# Editing documents

There are two ways to edit a document without downloading it first:

- **In the Document Library.** Web pages made in the Document Library, Markdown, plain text and a few data formats open in the Document Library's own editor. A web page that was uploaded as a file (an `.html` or `.htm` file from your computer) does not: check it out and download it instead, since the editor would keep only part of it.
- **In Microsoft Office.** Word, Excel, PowerPoint and Visio files open in the Office program installed on your computer, and every save goes straight back to infoRouter.

For any other file, check it out, download it, edit it on your computer and check it back in (see [Checking documents out and in](check-out-and-check-in.md)).

Editing is not offered for e-mail messages: their content can't be changed. Guests can't edit documents.

## Edit in the Document Library

These files open in the editor:

| File | Editor |
|---|---|
| Web pages (.html, .htm) | A formatted text editor with a toolbar |
| Markdown (.md) | The Markdown text, with a preview beside it |
| Plain text (.txt) | A text editor, with the same formatting toolbar as Markdown |
| Data files (.json, .xml, .yaml, .yml) | A code editor |
| Log files (.log) | Read only: you can look, not change |

To open a document in the editor:

1. Open the document's row menu (☰) and choose **Edit**, or select the document and press ++shift+w++.
   While a web page, Markdown or text document is open in the viewer pane, you can also click **Edit** there.
2. If the document is not checked out yet, the **Check out document** window opens. Click **Check out & edit**.
   If the document is already checked out to you, the editor opens straight away. A web page is checked out for you without asking.

**Edit** is not offered while someone else has the document checked out.

<!-- screenshot: editor-markdown | The editor with a Markdown document open: title, the formatting toolbar over the Markdown text on the left, preview on the right, Cancel, Save as Word, Save and Save & Check In at the top right -->

### Web pages

The toolbar has **Formatting** (headings), **Undo** and **Redo**, **Bold**, **Italic**, **Underline**, **Strikethrough**, **Link**, **Highlight**, **Text color**, **Alignment**, **Bulleted list**, **Numbered list**, **Quote**, **Code block**, **Insert table**, **Insert image** and **Horizontal rule**.

A web page that was made by filling in a form template opens as that form, with its saved values. Change the fields and save with the form's own button. See [Filling in a form](../templates/filling-in-a-form.md).

### Markdown

You type Markdown on the left and see the result on the right. Long lines wrap on both sides. Under the text, the editor counts lines, words and characters, as it does for plain text.

The toolbar above the text writes the Markdown for you. Select some text, or put the cursor on a line, and click:

| Buttons | What they do |
|---|---|
| **Heading**, **Subheading**, **Minor heading** | Make the line a heading of that size. Click the same button again to make it plain text. |
| **Bold**, **Italic**, **Strikethrough**, **Code** | Format the selected text. With nothing selected, they insert sample text, selected so you can type over it. Click again to take the format off. |
| **Link** | Makes the selected text a link and selects `url` for you to type the address over. |
| **Bulleted list**, **Numbered list**, **Quote** | Make each selected line a list item or a quote. Click again to take it off. |

**Bold**, **Italic** and **Link** also have keys: ++ctrl+b++, ++ctrl+i++ and ++ctrl+k++ (++cmd+b++, ++cmd+i++ and ++cmd+k++ on a Mac). Undo (++ctrl+z++, ++cmd+z++ on a Mac) takes back a toolbar change.

When the Markdown reads like a template, a panel above the editor shows the form it would produce and anything in it that does not work. See [Word and Markdown templates](../templates/word-and-markdown-templates.md).

### Plain text

The plain text editor has the same toolbar and keys as the Markdown editor (see above), and long lines wrap. A text file has no preview: the formatting stays in the file as the Markdown characters it types, such as `**bold**` or `# Heading`.

### Saving your changes

At the top right of the editor:

| Button | What it does |
|---|---|
| **Cancel** | Leaves the editor without saving. If you changed anything, infoRouter asks first. |
| **Save** | Saves your changes as a new version and takes you back to the folder. A text, Markdown or code file stays checked out to you. A web page is checked in by the save. |
| **Save & Check In** | Saves your changes, checks the document in and takes you back to the folder. |
| **Save as Word** | Markdown only. Saves the text as a new Word document in the same folder (see below). |

If you leave the editor with changes you have not saved, infoRouter asks what to do in the **Unsaved changes** window: **Save**, **Discard** or **Keep editing**.

!!! note "A file that is not text"
    If a document's name says it is text but its content is something else, the editor does not open it. You see **This file can't be edited here** instead, and nothing is changed. Click **Check in unchanged and go back** to release your check-out, or **Go back**.

### Save a Markdown document as Word

1. In the editor, click **Save as Word**.
2. In the **Save as Word** window, check the **Name of the Word document**. It starts with the Markdown document's name.
3. Under **The Markdown**, choose what happens to the Markdown document:
    - **Check in my changes**: save what is on screen as a new version of the Markdown.
    - **Leave it as it was**: check it in unchanged. Edits since the last save are not kept.
4. Click **Save as Word**.

The Word document is added to the folder, and the folder opens with the Word document shown. If a document with that name is already in the folder, choose another name.

## Edit in Microsoft Office

Office files open in Word, Excel, PowerPoint or Visio on your computer. The program must be installed there, and your administrator must have turned on editing in desktop programs on the server.

To open a document in Office:

- Open the document's row menu (☰) and choose **Edit**. Point at it to see which program it opens in, for example **Opens in Word on this computer**. Or select the document and press ++shift+w++.
- Or, while the document is open in the viewer pane, click **Edit in Word** (**Edit in Excel**, **Edit in PowerPoint**, **Edit in Visio**).

infoRouter shows **Opening "name" in Word.** and hands the document to the program. Then:

- The document stays checked out to you while the program has it open.
- Each time you save in the program, a new version is added in infoRouter.
- When you come back to the browser, the viewer pane shows the latest saved version: **Showing the latest saved version of "name".**

If nothing opens, the program is probably not installed on this computer. Check the document out and download it instead.

<!-- screenshot: viewer-edit-in-word | The viewer pane showing a .docx document with the Edit in Word button in its toolbar -->

These files open in Office:

| Program | Files |
|---|---|
| Word | .doc, .docm, .docx, .dot, .dotm, .dotx, .rtf |
| Excel | .xla, .xlam, .xls, .xlsb, .xlsm, .xlsx, .xlt, .xltm, .xltx, .xlw |
| PowerPoint | .pot, .potm, .potx, .ppa, .ppam, .pps, .ppsm, .ppsx, .ppt, .pptm, .pptx |
| Visio | .vdx, .vsd, .vsdm, .vsdx, .vss, .vssm, .vssx, .vst, .vstm, .vstx, .vsw, .vsx, .vtx |

OpenDocument files (.odt, .ods, .odp) and Access databases are not offered. Download them instead.

### When a document can't be opened in Office

The **Edit** action is not offered when the document can't be checked out: for example while someone else has it checked out, when it is cut off (see [Cutoff](../records/cutoff.md)) or when it is in an archive library. infoRouter checks again when you click, and tells you why if the document can't be opened:

| Message | What to do |
|---|---|
| **"name" is checked out by** *person* | Wait until they check it in. |
| **"name" is being processed by infoRouter. Try again in a moment.** | infoRouter is working on the document. Try again shortly. |
| **... its address is longer than the 255 characters Word accepts.** (218 for Excel) | Shorten the folder or document name, or check the document out and download it instead. |
| **... the server did not answer.** | Try again in a moment, or check the document out and download it instead. |
| **... the server is not set up for editing in desktop apps.** | Ask your administrator to check the server's WebDAV setup. Until then, check the document out and download it instead. |

## See also

- [Checking documents out and in](check-out-and-check-in.md)
- [Document versions](versions.md)
- [Creating documents](creating.md)
- [Viewing documents](viewing.md)
- [Keyboard shortcuts](../get-started/keyboard-shortcuts.md)
