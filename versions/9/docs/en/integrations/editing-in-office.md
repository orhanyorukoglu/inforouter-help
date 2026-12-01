---
v9_status: reviewed
help_id: integrations.editing-in-office
---

# Editing documents in Microsoft Office

You can open a Word, Excel, PowerPoint or Visio document straight from the Document Library into the Office app installed on your computer. You edit it there and save it as usual. infoRouter takes care of the check-out and saves each change as a new version.

This works over WebDAV, a standard way for desktop programs to open and save files on a web server. You don't need to set anything up on your computer, apart from having the Office app installed.

## Which documents open in Office

| App | File types |
|---|---|
| Word | .doc, .docm, .docx, .dot, .dotm, .dotx, .rtf |
| Excel | .xla, .xlam, .xls, .xlsb, .xlsm, .xlsx, .xlt, .xltm, .xltx, .xlw |
| PowerPoint | .pot, .potm, .potx, .ppa, .ppam, .pps, .ppsm, .ppsx, .ppt, .pptm, .pptx |
| Visio | .vdx, .vsd, .vsdm, .vsdx, .vss, .vssm, .vssx, .vst, .vstm, .vstx, .vsw, .vsx, .vtx |

Other files, such as PDFs, OpenDocument files (.odt, .ods, .odp) and Access databases, are not offered for editing in Office. To change one of them, check it out and download it (see [Checking documents out and in](../documents/check-out-and-check-in.md)).

## Open a document in Office

1. Open the document's row menu (☰) in the list and choose **Edit**. Point at it to see which app it opens, for example **Opens in Word on this computer**.

    Or, with the document open in the viewer pane, click **Edit in Word** (**Edit in Excel**, **Edit in PowerPoint**, **Edit in Visio**).

2. infoRouter shows **Opening "name" in Word…** while it checks that the document can be edited, then hands it to Word.
3. Edit the document in Word and save it.

You don't check the document out first, and you don't check it in afterwards:

- The document stays checked out to you while Word has it open. Others see it as checked out.
- Each save in Word adds a new version (see [Document versions](../documents/versions.md)).
- When you close the document in Word, the check-out is released.

When you come back to the browser with the document still open in the viewer pane, infoRouter looks for changes. If you saved a new version, the viewer shows it and says **Showing the latest saved version of "name".**

<!-- screenshot: office-edit-viewer | Viewer pane with a .docx open, the Edit in Word button in the toolbar, and the "Opening … in Word." message showing -->

!!! note "Nothing opened?"
    The browser cannot tell whether Office started. If nothing happens after the **Opening "name" in Word.** message, Word is probably not installed on this computer. Check the document out and download it instead.

## When Edit is not offered

**Edit** for Office and the **Edit in Word** button are only shown when:

- Your administrator has switched WebDAV on for infoRouter.
- The document is not checked out to someone else. If it is checked out to you, you can still open it.
- The document can be checked out. E-mail messages, cut-off documents and documents in an archive library cannot be.
- You are signed in. Guests can read and download documents, not edit them.

## If the document cannot be opened

infoRouter checks the document again when you click, and tells you why it can't hand it over:

| Message | What to do |
|---|---|
| **"name" is checked out by** someone | Wait until they check it in. |
| **"name" is being processed by infoRouter. Try again in a moment.** | infoRouter is working on the document. Try again shortly. |
| **"name" cannot be opened in Word: its address is longer than the 255 characters Word accepts.** | Shorten the folder or document name, or check the document out and download it instead. Excel's limit is 218 characters. |
| **"name" cannot be opened in Word: the server did not answer.** | Try again in a moment, or check the document out and download it instead. |
| **"name" cannot be opened in Word: the server is not set up for editing in desktop apps.** | Ask your administrator to check the server's WebDAV setup. Until then, check the document out and download it instead. |

If the server refuses the check-out for another reason, its own message is shown.

## The WebDAV URL of a document

Every document also has a WebDAV address you can copy, for example to open the document from another desktop program that edits over WebDAV.

1. Open the document's properties.
2. In the **General** card, click **Show URLs** under the path.
3. In the **Document URLs** window, the **WebDAV URL** row holds the address. Click its copy button to copy it.

Anyone who follows the address without an infoRouter session is asked to sign in first. See [Shortcuts and document URLs](../documents/shortcuts-and-urls.md) for the other addresses in that window.

## See also

- [Checking documents out and in](../documents/check-out-and-check-in.md)
- [Document versions](../documents/versions.md)
- [Editing documents](../documents/editing.md)
- [Downloading documents](../documents/downloading.md)
