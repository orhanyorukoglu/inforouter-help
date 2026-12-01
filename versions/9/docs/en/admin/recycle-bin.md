---
v9_status: reviewed
help_id: admin.recycle-bin
---

# Recycle bins

When a user deletes a document or folder, infoRouter does not remove it at once. It passes through recycle bins first, so it can still be restored. In the Control Panel you see every deleted item, whoever deleted it, and you can restore it or delete it permanently.

You need to be an administrator. The **Recycle Bins** pages are not shown to other roles. See [Users and administrative roles](users-and-roles.md).

The sidebar group **Recycle Bins** has three pages:

| Page | What it is for |
|---|---|
| **System Recycle Bin** | Where deleted items go, how many wait at each stage, and the actions on the bins as a whole. |
| **Users' Recycle Bins** | Every user whose own recycle bin holds something, and how much. |
| **Find Deleted Items** | A search over every deleted document and folder, to restore or permanently delete particular items. |

## Where a deleted item goes

A deleted item passes through three stages. The **System Recycle Bin** page shows them in order, with the number of items, documents, folders and size at each.

1. **Users' recycle bins.** A deleted document or folder first waits in the recycle bin of the user who deleted it. That user sees it there and can restore it (see [My recycle bin](../my-work/recycle-bin.md)). If one user deletes another user's document, it goes to the recycle bin of the user who deleted it.
2. **System Recycle Bin.** The item moves here when the user empties their recycle bin, or after the period set in **Moved after**. Users no longer see these items. An administrator can still find and restore them.
3. **Being deleted.** After the period set in **Deleted for good after**, items in the **System Recycle Bin** are deleted for good. Nobody can restore them.

Between the stages the page shows the two periods. **Never** means the item only moves on when its user empties the bin, or, for the second period, only when an administrator deletes it.

Under each stage with a list, **Show them** opens **Find Deleted Items** on those items. Under the first stage, **By user** opens **Users' Recycle Bins**.

<!-- screenshot: admin-system-recycle-bin | System Recycle Bin page with the three stages, both periods set, demo counts -->

## Set the two periods

The periods are set in **Application Parameters** (in **Settings**), in the **Recycle bin** card:

- **Move from users' recycle bins after**: how many months items stay in the recycle bin of the user who deleted them before they move to the system recycle bin. **0** leaves them in the user's recycle bin.
- **Delete permanently from the system recycle bin after**: how many months items stay in the system recycle bin before they are permanently deleted and can't be restored. **0** keeps them until an administrator deletes them.

Both are in months, from 0 to 36. Click **Save** in the bar at the foot of the page. See [Settings](settings.md).

!!! warning "A shorter period deletes items sooner"
    If you shorten **Delete permanently from the system recycle bin after**, items older than the new period are permanently deleted at the next clean-up and can't be restored.

If a period was saved as more than 36, the page warns that it was probably meant as days: an earlier version of this page asked for days. Enter a value in months and save.

## Move users' recycle bins to the System Recycle Bin now

You can move items on without waiting for the period. Nothing is deleted, but once moved, only an administrator can restore them.

**Everyone's bins.** On the **System Recycle Bin** page, under **Users' recycle bins**, click **Move all now** and confirm with **Move items**. If the move is cut off, what moved stays moved: run it again to move the rest.

**One user's bin.**

1. Open **Users' Recycle Bins**.
2. Click the row's menu and choose **Move to the System Recycle Bin**.
3. Confirm with **Move items**.

## Users' Recycle Bins

This page lists every user whose recycle bin holds something. The line under the title gives the totals.

| Column | What it means |
|---|---|
| **User** | The user's name. **No owner (user deleted)** when the user no longer exists. |
| **Documents**, **Folders** | How many of each wait in that user's bin. |
| **Size** | Their total size. |

Type in **Filter by user name** to narrow the list. Click a column heading to sort.

The row's menu has **Show their items**, which opens **Find Deleted Items** on that user's deletions, and **Move to the System Recycle Bin**.

## Find a deleted item

Open **Find Deleted Items**, or click **Find a deleted item** on the **System Recycle Bin** page. It lists every deleted document and folder, in users' recycle bins and the **System Recycle Bin**, newest first.

Narrow the list with the filters at the top. Each applies as you set it:

- **Name**: type part of the name and press Enter. You can also use wildcards, for example `*report*`.
- **Waiting in**: **Any recycle bin**, **Users' recycle bins** or **System Recycle Bin**.
- **Library**: **All libraries** or one library.
- **Deleted by**: choose a user to show only what they deleted.
- **Deleted from** and **to**: the range of deletion dates.

**Clear filters** resets them all.

| Column | What it means |
|---|---|
| **Name** | The document or folder. |
| **Deleted from** | Where it was when it was deleted. |
| **Size** | Its size. |
| **Deleted** | When it was deleted. |
| **Deleted by** | Who deleted it. |
| **Waiting in** | **System Recycle Bin**, or **User's recycle bin** for the bin of the user who deleted it. |

Click a column heading to sort.

<!-- screenshot: admin-find-deleted-items | Find Deleted Items with a few demo rows, one selected, filters visible -->

## Restore items

A restored item goes back to its original location.

1. In **Find Deleted Items**, click the row's menu and choose **Restore**.
2. Confirm with **Restore**.

To restore several, tick their boxes and click **Restore** above the list. You can select items on the page you are viewing; changing the page, the sort or a filter clears the selection.

## Delete items permanently

1. In **Find Deleted Items**, click the row's menu and choose **Delete permanently**.
2. Confirm with **Delete permanently**.

To delete several, tick their boxes and click **Delete permanently** above the list.

To empty the whole **System Recycle Bin**:

1. On the **System Recycle Bin** page, under **System Recycle Bin**, click **Delete all permanently…**.
2. Type **DELETE** and click **Delete permanently**. Keep the window open until it finishes.

Items still in users' own recycle bins are kept. If some items could not be deleted, infoRouter says how many and why.

!!! warning "This can't be undone"
    Permanently deleted items cannot be restored.

## See also

- [My recycle bin](../my-work/recycle-bin.md)
- [Deleting documents](../documents/deleting.md)
- [Settings](settings.md)
