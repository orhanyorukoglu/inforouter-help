---
v9_status: reviewed
help_id: documents.check-out-and-check-in
---

# Checking documents out and in

Checking out a document reserves it for you. While it is checked out, nobody else can upload a new version of it. When you are done, you check it in with your changed file, and infoRouter saves that file as a new version.

Everyone can still open, read and download a checked-out document.

## Check out a document

1. Select one or more documents in the list.
2. Click **Check out** in the toolbar, or open a document's row menu (☰) and choose **Check out**.

You can also click **Check out** in the viewer pane while a document is open.

The document is now checked out to you. Its **Status** shows a **Checked out** pill; point at it to see who holds the document.

Checking out does not download the file. To work on it on your computer, download it or open it in its program (see [Editing documents](editing.md)).

!!! note "Documents that cannot be checked out"
    - **E-mail messages.** An e-mail's content can't be changed.
    - **Cut-off documents.** A cut-off document's content stays as it is. It can still be opened and downloaded.
    - **Documents in an archive library.**

Check out and check in are not offered on a phone. Undo checkout is.

## Check out and edit

For documents you edit in the Document Library itself, use **Edit**. If the document is not checked out yet, infoRouter asks you to check it out first: click **Check out & edit**, and the document opens in the editor.

## Check in a document

1. Select the checked-out document. Check in works on one document at a time.
2. Click **Check in** in the toolbar or the row menu.
3. In the **Check in document** window, drop your changed file in the **File** box, or click the box to choose it.
   The file name and extension must match the document's name exactly.
4. Fill in what you need (all optional):

    | Field | What it does |
    |---|---|
    | **Version comment** | A note saved with the new version, such as what changed. |
    | **New version number** | Major, minor and revision. Starts at the current version with the revision raised by one. The **Current version number** is shown above it. |
    | **Percent complete** | The document's completion status. |
    | **Submit to workflow** | Sends the new version to a workflow when it is checked in. Shows why when Workflow is not available. |
    | **Keep checked out** | Saves the new version but keeps the document checked out to you, so you can carry on working. |
    | **Send mail to subscribers** | On by default. Turn it off to check in without notifying the document's subscribers. |
    | **Do not publish this version** | Saves the version without publishing it (see [Publishing rules](publishing.md)). |

5. Click **Check in**.

While a large file uploads, **Cancel upload** stops it. The document then stays checked out to you and nothing is saved.

!!! tip "Drag and drop"
    You can also drop a file with the same name onto the document list of the folder that holds it, while it is checked out to you. infoRouter asks **Check in "name"?** Click **Check in** to save it as a new version and release your check-out, or **Skip** to leave it.

A cut-off document cannot be checked in: its content can no longer change.

## Undo a check-out

Undo checkout releases the document without saving a new version. Any changes you made on your computer are not uploaded.

- Select one or more checked-out documents and click **Undo checkout**, or
- In the **Check in document** window, click **Undo check out**.

### Release someone else's check-out

Anyone with full control of the document can release a check-out someone else holds. Administrators and the managers of the document's library always have full control. Use it when a colleague is away and the document is needed.

1. Open the document's menu (☰) and choose **Undo checkout (held by** *name***)**, or select the document and choose **Undo checkout** from the **Edit** menu.
2. The window names the person who has the document checked out. Their changes that are not checked in are not saved to infoRouter, and they can no longer check the document in.
3. Click **Undo checkout**.

Without full control, **Undo checkout** is not in the document's menu, and in the **Edit** menu it is greyed out with the reason. If infoRouter refuses the release, it says why.

## Keyboard shortcuts

| Action | Keys |
|---|---|
| Check out | ++shift+e++ |
| Check in | ++shift+i++ |
| Undo checkout | ++shift+r++ |

These work while the shortcut letters are switched on (see **Keyboard shortcuts** in your user menu).

## Finding your checked-out documents

**Checked out**, under **My work** in the library rail, lists the documents checked out to you. See [Checked out documents](../my-work/checked-out.md).

## See also

- [Document versions](versions.md)
- [Uploading documents](uploading.md)
- [Editing documents](editing.md)
