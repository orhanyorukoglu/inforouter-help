---
v9_status: reviewed
help_id: documents.completion-status
---

# Completion status

A document's completion status records how far along it is, from 0% to 100%. When a document is 100% complete, it can also carry the date it was completed.

You can set the completion status of one document, of many at once, or of every document in a folder.

## Set the completion status

1. Select one or more documents or folders in the list.
2. Open the **Advanced** menu in the toolbar and choose **Completion status**.
3. In the **Set completion status** window, choose a value under **Percent complete**: from **0% (incomplete)** through 10% steps to **100% (complete)**. The window opens on **100% (complete)**.
4. At 100%, you can enter a **Completion date**. It is optional, and must be today or earlier.
5. Click **Apply**.

The button shows **Applying…** with a count while each document is updated. When it is done, a message tells you how many documents were updated. If some could not be updated, the message says how many failed and gives the server's reason for the first one.

<!-- screenshot: completion-status-dialog | Set completion status window for two selected documents, Percent complete at 100% (complete), Completion date filled in, the 100% warning visible -->

!!! warning "100% complete"
    When you choose 100%, the window warns: "Documents marked 100% complete will be locked from further modification and cannot be checked out."

## Folders

When you select a folder, the change applies to every document in it and in all of its subfolders. The window first looks through the folders, then says how many documents it will apply to, across how many folders and subfolders.

A document that is selected directly and also sits in a selected folder is updated once.

If the selected folders hold no documents, the window says so, and **Apply** stays unavailable.

## Other places to set it

- When you check in a document, the **Check in document** window has a **Percent complete** field (see [Checking documents out and in](check-out-and-check-in.md)).
- A document's properties show a **Completion status** section with **Percent complete** and **Completion date** (see [Properties panel](../metadata/properties-panel.md)).

## Keyboard shortcut

| Action | Keys |
|---|---|
| Set completion status | ++alt+c++ |

See [Keyboard shortcuts](../get-started/keyboard-shortcuts.md).

## See also

- [Checking documents out and in](check-out-and-check-in.md)
- [Properties panel](../metadata/properties-panel.md)
