---
v9_status: reviewed
help_id: documents.copy-and-move
---

# Copying and moving documents

**Copy to…** puts a copy of the selected documents in another folder and leaves the originals where they are. **Move to…** takes them out of their folder and puts them in another one. Both work on folders too, and on a mix of documents and folders.

## Copy or move documents

1. In the list, select the documents.
2. Choose **Edit › Copy to…** (++shift+o++) or **Edit › Move to…** (++shift+m++). You can also open a document's row menu (☰) and choose **Copy to…** or **Move to…**.
3. In the window that opens, find the destination folder (see below).
4. Click **Copy here** or **Move here**.

infoRouter then copies or moves the items one by one and shows its progress. When everything went through, the window closes by itself. Otherwise it stays open with a count, for example **Finished — 4 succeeded, 1 skipped, 1 failed**, and lists each item that failed with the reason. Click **Close** when you have read it.

To move the document you have open in the viewer, click **Move** beside its **Path** on the **Properties** tab.

<!-- screenshot: copy-move-picker | The Move window for two selected documents, Browse tab open inside a library, one folder highlighted, Destination line and the Move here button visible -->

## Choose the destination

The window lists folders only. Its tabs give four ways to reach one:

- **Browse**: start from your libraries and go down. Click a folder's name to open it, or the arrow (**Go up one level**) to go back. Click elsewhere on a row to choose that folder without opening it.
- **Favorites**: your favorite folders.
- **Clipboard**: the folders you have added to the clipboard.
- **Search**: type part of a folder's name and press ++enter++ or click **Search**. Use `*` as a wildcard.

The chosen folder is shown at the bottom as **Destination:**. On the **Browse** tab, if you have not clicked a row, the folder you are in is the destination. Click the × beside it (**Clear selection**) to undo a choice.

### Make a new folder on the way

On the **Browse** tab, click **New folder**, type a name and click **Create**. The folder is made inside the one you are looking at and is chosen as the destination. You can't make one at the top level, where the libraries are listed. A folder name can't contain `\ / : * ? " < > |`.

### When a folder can't be chosen

infoRouter checks the destination as you choose it. If the items can't go there, **Copy here** or **Move here** stays greyed out and the reason is shown in red at the bottom. The reasons are:

- The folder is past its cutoff date, so nothing new can be added to it.
- The folder's rules do not allow new documents (or new folders) to be added.
- You do not have the right to create documents (or folders) in it.
- You are moving a folder to another library, and you are not allowed to move it out of its library.

## When the name is already taken

If the destination already holds an item with the same name, the **Name already exists** window asks what to do:

- **Skip**: leave the existing item alone and go on with the next one.
- **Rename**: add **(2)**, **(3)** and so on to the name until it is free. For a document, the number goes before the extension, for example `Report (2).pdf`.
- **Cancel batch**: stop. The items already done stay done; the rest are not copied or moved.

When more items are still to come, tick **Apply to all remaining conflicts in this batch** to give the same answer to every later clash without being asked again.

## What can't be moved

- A cut-off document can't be moved. infoRouter says so before you choose a destination, for example **This document is cut off, so it cannot be moved.** If only some of the selected items are cut off, nothing is moved. Cut-off documents can still be copied. See [Cutoff](../records/cutoff.md).
- A folder you are not allowed to move: in the **Edit** menu, **Move to…** is greyed out and says why.

Guests are not offered **Copy to…** or **Move to…**.

## Copying a folder

When you copy a folder, everything in it is copied too. If the server could not copy some of the items inside, the progress window counts them (**items inside not copied**) and lists them with the reason. The folder itself still counts as copied.

## See also

- [Folders](../library/folders.md)
- [Clipboard](../library/clipboard.md)
- [Favorites](../my-work/favorites.md)
- [Keyboard shortcuts](../get-started/keyboard-shortcuts.md)
