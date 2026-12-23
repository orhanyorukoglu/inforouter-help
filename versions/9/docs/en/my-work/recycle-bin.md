---
v9_status: reviewed
help_id: my-work.recycle-bin
---

# My Recycle Bin

When you delete a document or a folder, infoRouter moves it to your recycle bin instead of deleting it for good. You can restore it from there, to the folder it was deleted from or to another folder, until the bin is emptied.

Disposing of documents is different: disposal is permanent, and disposed items do not go to the recycle bin.

## Open your recycle bin

Click the trash can icon (**My Recycle Bin**) in the top bar. The **My Recycle Bin** page opens.

The icon is not shown on a phone.

To leave the page, click **Back** at the top left.

<!-- screenshot: my-recycle-bin | The My Recycle Bin page with a few deleted documents and one folder, Refresh and Empty My Recycle Bin buttons visible -->

## What the list shows

| Column | What it means |
|---|---|
| **Name** | The deleted document or folder. |
| **Size** | The size of the document. For a folder, the size of everything that was in it when it was deleted. **—** when the size is not known. |
| **Original path** | The folder the item was deleted from. **Restore** puts it back there. |
| **Date deleted** | The date and time it was deleted. |
| **Deleted by** | Who deleted it. This column appears only when someone other than you deleted an item in your bin. |
| **Status** | Appears when an item has moved to the system recycle bin. That item is marked in a tinted pill, because an administrator may have to restore it. |

A sentence above the list says how long items are kept: how many months they stay in your recycle bin before they move to the system recycle bin, and how many months the system recycle bin keeps them before deleting them for good. It follows your installation's settings.

Items in the recycle bin are no longer live documents, so you cannot preview them or expand their rows.

If your recycle bin is empty, the page says **Your recycle bin is empty**.

To read the list again, click the refresh button (**Refresh recycle bin**).

## Restore an item

**Restore** puts a document or folder back in its original location, the folder shown under **Original path**. **Restore to…** puts it in a folder you choose, for example when the original folder no longer exists.

**One item:**

1. Open the row's menu (☰) and choose **Restore**.
2. In the **Restore item** window, click **Restore**.

**Several items:**

1. Select the items in the list.
2. Click **Restore** on the action bar.
3. Confirm with **Restore**. The items go back to their original locations.

If an item cannot be restored, infoRouter shows the reason. The other items are still restored, and the ones that failed stay selected.

## Restore to another folder

1. Open the row's menu (☰) and choose **Restore to…**, or select several items and click **Restore to…** on the action bar.
2. In the folder picker, go to the folder the items should go into. A folder you cannot add to says why, and cannot be chosen: you need the right to create documents (or folders, for a folder) there, and the folder's rules must accept new items.
3. Click **Restore here**.

infoRouter says how many items were restored. If an item cannot be restored, it shows the reason and restores the rest.

## Empty your recycle bin

Emptying the recycle bin moves everything in it to the system recycle bin.

1. Click **Empty My Recycle Bin**. The button is shown only when the bin has something in it.
2. In the **Empty your recycle bin?** window, click **Empty My Recycle Bin**.

!!! note
    You can no longer restore the items yourself. An administrator can, until they are deleted from the system recycle bin.

You cannot remove a single item from the recycle bin. You can only empty the whole bin.

If infoRouter could not empty the bin, the reason is shown in the window, and the list is read again in case some items were moved.

## See also

- [Deleting documents](../documents/deleting.md)
- [Folders](../library/folders.md)
- [Managing the recycle bins](../admin/recycle-bin.md)
