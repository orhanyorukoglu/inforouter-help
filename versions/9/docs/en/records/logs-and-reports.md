---
v9_status: reviewed
help_id: records.logs-and-reports
---

# Logs and reports

infoRouter records what happens to documents and folders: who created them, checked them out and in, added or deleted versions, deleted or disposed of them, changed their security, owner or classification, reviewed them and viewed them. The **Logs & reports** tab of a document or folder runs these logs as reports, so you can answer audit questions about that item.

The tab is not shown when you are signed in as a guest.

## Open a report

1. Open the document or folder's properties.
2. Click the **Logs & reports** tab. It lists the reports available for this kind of item, each with a short description.
3. Click a report. It opens in its own window, titled with the report's name and showing the item it covers.
4. For a report that covers a period, set **From** and **To**, or click **Last 30 days**, **Last 60 days** or **Last 90 days**. The dates start on the last 30 days.
5. Click **Run report**.

Nothing is read until you click **Run report**. If you change the dates afterwards, the window says **The dates have changed. Run the report to apply them.** Click **Run report** again to see the new period. If **From** is after **To**, the window says so and **Run report** is unavailable.

Some logs take no dates: **SOX review log**, **ISO/Periodic review log**, **Classification log** and **View log**. For these the window says **This log covers everything recorded. Run the report to see it.** and offers **Run report** alone.

The window can be resized by dragging, which helps with long logs. Click **Close** when you are done.

<!-- screenshot: logs-reports-window | A folder's Logs & reports tab with the Check-ins report open, Last 30 days selected and a few rows listed -->

!!! note "An empty log"
    If a log appears empty, it may be disabled in the library's policies. See [Library policies](../admin/library-policies.md).

## The reports

| Report | Documents | Folders | Dates | What it lists |
|---|---|---|---|---|
| **New documents and folders** | | ✓ | ✓ | Documents and folders created in this folder. |
| **New versions** | ✓ | ✓ | ✓ | Versions created. |
| **Check-outs** | ✓ | ✓ | ✓ | Who checked out a document, and when. |
| **Check-ins** | ✓ | ✓ | ✓ | Who checked in a document, and when. |
| **Version deletes** | ✓ | ✓ | ✓ | Versions deleted. |
| **Folder and document deletes** | | ✓ | ✓ | Documents and folders deleted from this folder or below it, and the ones restored. |
| **Disposition logs** | | ✓ | ✓ | Documents and folders disposed of in this folder or below it. |
| **SOX review log** | ✓ | | | SOX compliance reviews of the document. |
| **ISO/Periodic review log** | ✓ | | | ISO and periodic reviews of the document. |
| **Classification log** | ✓ | ✓ | | Changes to the item's classification. |
| **View log** | ✓ | | | Who opened the document, and which version. |
| **Security audit log** | ✓ | ✓ | ✓ | Changes to the item's security. |
| **Ownership changes** | ✓ | ✓ | ✓ | Changes of owner. |

A report that finds nothing says so and, for a dated report, names the period, for example "No check-ins recorded for this document between Sep 16, 2026 and Oct 16, 2026."

### New documents and folders

Each row shows the new document or folder, where it is when it is not directly in this folder, who created it and when.

### New versions and Version deletes

On a folder, each row shows the document, the version number, who created or deleted the version and when. On a document, each row leads with the version, for example **Version 3**.

In **Version deletes**, a **Last version** label marks a row where the deleted version was the document's last one.

On a document with fewer than 10 versions, **New versions** shows the document's version list straight away, with no dates to choose: **Version**, **Created by**, **Created on**, **Size** and **Comment**. See [Document versions](../documents/versions.md).

### Check-outs and Check-ins

Each row shows who checked the document out or in and when. The dates are shown in your own date format. On a folder, it also names the document. The count at the top reads, for example, **4 check-ins recorded**.

### Folder and document deletes

This report covers the folder and everything below it. Each row shows the document or folder, its location below this folder, who acted and when, and the action the server recorded: **RECYCLE** (moved to the recycle bin), **RECYCLE EMPTIED** (moved on to the system recycle bin), **PURGE** (removed for good) or **RESTORE**. Items that came back from the recycle bin appear here too. See [Deleting documents](../documents/deleting.md) and [Recycle bin](../my-work/recycle-bin.md).

### Disposition logs

This report covers the folder and everything below it. Each row shows the disposed document, folder or library, its location, who disposed of it, when, and the reason recorded at the time. See [Disposition](disposition.md).

### SOX review log and ISO/Periodic review log

Each entry shows **Reviewed by** with the reviewer's name and the date, the version reviewed, and the reviewer's comment (or **No comment recorded.**). The newest review is first. See [Periodic review](periodic-review.md).

### Classification log

Each entry shows **Changed by** with the name and date, the classification level before and after, and the **Downgrade on** and **Declassify on** dates before and after. **Reason** and **Agency** appear when they were recorded. The most recent change is marked **Latest**. On a folder, the log also holds entries for folders and documents below it. Those entries name their object first: its name, **Folder** or **Document**, and its path. Entries for the item itself do not. See [Classification](classification.md).

### View log

A table with three columns: **Viewed by**, **Version** and **Viewed on**, newest first.

You can also reach it from the document's **General** tab: open the **View log** card and click **View log**. That window shows the same columns ten views at a time, with the total number of views and page buttons at the bottom.

### Security audit log

Each entry is one security change, showing **Applied by** with the name and date, whether the access list was **Inherited** or **Custom**, and **Anonymous allowed** when anonymous access was on. Below that, each line names **All library members**, a group or a user, and the access they were given. On a folder, each entry also names the document or folder it applies to, since the log includes the items below it. Each entry also shows how many items the change reached, for example **12 items** or **1 item**. See [Access lists](../security/access-lists.md).

### Ownership changes

Each entry shows **Changed by** with the name and date, and the previous owner and the new owner. On a folder, each entry also names its object: the name, **Folder** or **Document**, and the path. On a document, only entries for that document are shown. The most recent change is marked **Latest**. See [Changing the owner](../documents/changing-owner.md).

## See also

- [Records management overview](overview.md)
- [Checking documents out and in](../documents/check-out-and-check-in.md)
- [Folder properties](../library/folder-properties.md)
