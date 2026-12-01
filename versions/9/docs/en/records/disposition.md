---
v9_status: reviewed
help_id: records.disposition
---

# Disposing of documents and folders

Disposal permanently removes documents and folders that are governed by a retention and disposition schedule. It is the last step in an item's life as a record. Disposed items are purged: they do not go to the Recycle Bin and cannot be restored.

Only items on an active retention and disposition schedule can be disposed. To put an item on a schedule, see [Retention schedules](retention.md).

## Before you start

- **Dispose** is on the **Advanced** menu, in the **Records** section. It is greyed out until you select at least one document or folder.
- Disposal belongs to the Compliance module. If your installation is not licensed for it, or the module is read-only, **Dispose** is greyed out and hovering over it gives the reason.
- Disposing a folder disposes every eligible document inside it as well, and then the folder itself.

## Dispose of items

1. In the list, select the documents and folders you want to dispose of.
2. On the **Advanced** menu, choose **Dispose**.
3. Read the list in the **Dispose** window. It names every item that will be disposed. Folders end in `/`.
4. Optionally, type a **Disposition comment**, for example why these items are being disposed. It can be up to 255 characters long and is recorded on the disposition log entry written for each item.
5. Click **Dispose**.

The button shows the progress as it works, for example **Disposing… 3/10**. When every item has been disposed, infoRouter confirms how many and closes the window.

<!-- screenshot: records-dispose-window | Dispose window with two documents and one folder listed, the red permanence warning, and a disposition comment typed -->

!!! warning "Disposal cannot be undone"
    Disposed items are purged, not moved to the Recycle Bin.

If your administrator has infoRouter ask for your password again before this action, the **Confirm your password** window opens first. See [When infoRouter asks for your password again](../get-started/signing-in.md#when-inforouter-asks-for-your-password-again).

## Items that are not on a schedule

infoRouter checks the selection before anything is disposed. Items that are not on a retention and disposition schedule are left out:

- If only part of the selection is on a schedule, the window says what will be disposed (for example **Will dispose 2 documents and 1 folder.**) and lists the skipped items by name under **Skipping**.
- If nothing you selected is on a schedule, the window says there is nothing to dispose, and the **Dispose** button stays greyed out.

A folder that is not on a schedule of its own is skipped as a whole, even if some documents inside it are on a schedule. To dispose of those documents, open the folder and select them.

## If something could not be disposed

When infoRouter refuses an item, or a folder contains documents it could not dispose of, the window stays open and shows a report instead of closing:

- The first line says how many problems were reported, and either **Nothing was disposed.** or **Everything not listed here was disposed.**
- Each problem names the item, the folder it was in where that applies, and the reason infoRouter gave.

Click **Close** when you have read it.

## See also

- [Retention and disposition](overview.md)
- [Retention schedules](retention.md)
- [Cutoff dates](cutoff.md)
- [Logs and reports](logs-and-reports.md)
