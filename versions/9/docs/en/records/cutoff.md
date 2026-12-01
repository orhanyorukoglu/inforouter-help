---
v9_status: reviewed
help_id: records.cutoff
---

# Cutoff dates

A cutoff date closes a document or folder to further change. It records that the item is finished: from then on it stays as it is and where it is. Records managers set cutoff dates to mark the point where a file becomes a record.

Cutoff is part of the Compliance module. If your installation is not licensed for it, or the module is read-only, the **Cutoff date** menu item is not available and the dialog explains why.

## What a cutoff changes

**A cut-off document** can still be opened, downloaded and copied, and its properties, comments and workflows stay open. It cannot be:

- checked out or edited, and no new version can be added,
- moved,
- deleted.

**A cut-off folder** cannot be renamed or moved, its description and custom properties cannot be changed, and nothing new can be added to it. It cannot be deleted. Its rules, owner and security can still be changed.

A folder is only cut off once every document inside it is. One document that is still open leaves the folder open too.

If you select several items to move or delete and any of them is cut off, the whole action is refused, not just the cut-off part.

## How you can tell an item is cut off

- **In the list.** A cut-off document or folder has a **Cut off** pill beside its name. Point at it to see the date, for example "Cut off on Sep 25, 2026".
- **Beside the folder name.** When you open a cut-off folder, a **Cut off** pill appears beside its name, and the **New** menu says the folder is cut off and that new items cannot be created there.
- **When you open the folder.** If the folder has contents, a message tells you when it was cut off and what that means.
- **In the properties.** The **Cutoff date** card on the **General** tab shows the date, or **—** if none is set.

<!-- screenshot: records-cutoff-pill | Document list with one document row showing the amber "Cut off" pill beside its name, tooltip "Cut off on <date>" visible -->

## Set a cutoff date on several items

1. In the list, select the documents and folders.
2. Open the **Advanced** menu and choose **Cutoff date** (shortcut <kbd>Alt</kbd>+<kbd>O</kbd>).
3. In the **Set cutoff date** dialog, under **Action**, choose **Set date**.
4. Enter the **Cut-off date**.
5. If you selected folders, choose the **Folder scope**:
    - **Apply to subfolders**: also set the date on every folder below.
    - **Apply to documents in folders**: also set the date on the documents inside, so the folders are closed in the same pass.
6. Click **Apply**.

<!-- screenshot: records-cutoff-dialog | Set cutoff date dialog with two documents and a folder selected, Set date chosen, a date entered, both Folder scope boxes visible -->

The date must fall in a set window, and dates outside it are not offered:

- **Not in the future.** A cutoff records that an item is already closed to change.
- **Not before the document was created or last changed.** With several documents selected, the date cannot be earlier than the latest of those days.

The note under the date box shows the window, for example "Any date from Sep 25, 2026 to today."

When the dialog finishes, infoRouter tells you how many items it updated. If some were refused, it says how many, with the reason for the first one.

## Remove a cutoff date from several items

1. Select the items and choose **Advanced** > **Cutoff date**.
2. Under **Action**, choose **Remove date**.
3. For folders, choose **Apply to subfolders** and **Apply to documents in folders** to clear the date below the folder too.
4. Click **Remove**.

Once the cutoff date is removed, the items can be changed again.

## Set or change one item's cutoff date

You can also work from the item's properties, on the **General** tab, in the **Cutoff date** card.

**A document:**

1. Click **Set date…** (or **Change…** if a date is set).
2. Enter the date and click **Apply**. **Cancel** leaves it as it was.

To remove it, click **Remove** and confirm in the **Remove cutoff date** window. The document becomes editable again.

**A folder:**

1. Click **Set date…** (or **Change…**).
2. Enter the date. Turn on **Apply to subfolders** to set it on all nested folders, and **Apply to documents** to set it on the documents in this folder (and in nested folders, if subfolders are included).
3. Click **Apply**.

To remove it, click **Remove**. In the **Remove cutoff date** window, choose **Also remove from subfolders** and **Also remove from documents** if the removal should go below this folder, then click **Remove**.

If the folder's date is set but some items below it are refused, infoRouter tells you how many, and names the first one with the reason.

## See also

- [Retention schedules](retention.md)
- [Disposition](disposition.md)
- [Archive libraries](archive-libraries.md)
- [Folder properties](../library/folder-properties.md)
- [Checking documents out and in](../documents/check-out-and-check-in.md)
