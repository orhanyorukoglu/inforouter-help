---
v9_status: reviewed
help_id: records.retention
---

# Retention schedules

A retention and disposition schedule says how long a document or folder must be kept, and what happens to it afterwards. Records managers put documents and folders on a schedule in the Document Library. When the schedule's time is up, the items can be disposed of (see [Disposing of documents and folders](disposition.md)).

The schedules themselves are defined by an administrator in the Control Panel. In the Document Library you pick one of them; you cannot create or change a schedule here.

## Before you start

- Retention schedules belong to the Compliance module. If your installation is not licensed for it, or the module is read-only, the menu item is greyed out and hovering over it gives the reason. When the module is read-only you can still see the schedule on an item in its properties, but you cannot set, change or remove one.
- **Retention schedule** is on the **Advanced** menu, in the **Records** section. It is greyed out until you select at least one document or folder. The keyboard shortcut is Alt+R.

## Put documents and folders on a schedule

1. In the list, select the documents and folders.
2. On the **Advanced** menu, choose **Retention schedule**.
3. In the **Set retention & disposition schedule** window, leave **Action** on **Apply schedule**.
4. Under **Schedule**, click **Choose a schedule…** and pick one (see [Choose a schedule](#choose-a-schedule)).
5. If you selected folders, decide under **Cascade to folder contents** how far the schedule reaches:
    - **Include subfolders**: also put the folders inside each selected folder on the schedule.
    - **Include documents inside folders**: also put the documents inside each selected folder on it.

    These apply to what is inside the selected folders. Documents you selected yourself always get the schedule.
6. Click **Apply**.

The button shows the progress as it works, for example **Applying… 3/10**. When it finishes, infoRouter tells you how many items now have the schedule. If some items could not be changed, it says how many failed and gives the server's reason for the first one.

<!-- screenshot: records-retention-set | Set retention & disposition schedule window with Apply schedule chosen, a schedule picked, and the two folder cascade checkboxes visible -->

## Take documents and folders off a schedule

1. Select the documents and folders.
2. On the **Advanced** menu, choose **Retention schedule**.
3. Under **Action**, choose **Remove schedule**.
4. If you selected folders, choose under **Cascade removal to folder contents** whether to remove it from their subfolders (**Include subfolders**) and documents (**Include documents inside folders**) as well.
5. Click **Apply**.

## Choose a schedule

The **Select retention & disposition schedule** window lists every schedule. Under each name you see its description or, when it has none, its retention and disposition types.

- Type in **Filter by name or description…** to narrow the list. It matches the name, the description and the retention and disposition types.
- The schedule the item already has is marked **CURRENT**.
- Click a schedule and then **OK**, or double-click it.

**OK** stays greyed out until you pick a schedule other than the current one.

<!-- screenshot: records-retention-picker | Select retention & disposition schedule window with several schedules, one marked CURRENT and another highlighted -->

## See and change a document's schedule

Open the document's properties and go to the **Retention** tab. The **Retention & disposition** card shows:

| Field | What it means |
|---|---|
| **Retain until** | When the retention period ends. |
| **Disposition date** | When the document is due for disposal. |
| **Schedule**, **Reference #**, **Authority**, **Records series** | Which schedule the document is on, and the reference it was written from. |
| **Retention**, **Retention trigger** | The kind of retention and its length, and the event that starts it. |
| **Disposition**, **Disposition trigger** | What happens at the end, after how long, and the event that starts it. |
| **Transfer agency**, **Transfer folder** | Where the document goes when the schedule transfers it. |
| **Reference URL** | A link to the schedule's documentation. |
| **Schedule applied** | Who put the document on this schedule, and when. |

A field is left out when the schedule has no value for it.

When the document has been on more than one schedule, or a schedule was taken off, a **Schedule history** list appears. Newest first, each line reads **Applied** and the schedule's name, or **Schedule removed**, then **by** the person who did it and when.

To change the schedule:

1. Click **Change…** beside **Schedule**.
2. Pick a schedule, or pick **None** to remove the one the document has. Click **OK**.
3. A preview of the new schedule appears, marked **Pending — click Apply to save**. Click **Apply**.

To take the document off its schedule, click **Remove retention** and confirm with **Remove**. The document is then governed by no retention schedule.

## See and change a folder's schedule

Open the folder's properties and go to the **Retention** tab. The **Retention & disposition** card shows the **Schedule**, **Retain until** and **Disposition date**, followed by the rest of the schedule's details, the same ones a document shows.

1. Click **Set schedule…** (or **Change…** if the folder has one) and pick a schedule.
2. In the **Apply retention schedule** window, **This folder** is always included. Turn on **Include subfolders** and **Include documents** to put the folder's contents on the schedule too.
3. Click **Apply**.

To take the folder off its schedule, click **Remove**. In the **Remove retention schedule** window, choose whether to remove it from the subfolders and documents as well, then click **Remove**.

## See schedules in the list

A folder on a schedule shows it in the **Status** column: the schedule's name, followed by the state of its dates:

- **Retained until** a date, while the retention period runs.
- **Retention ended**, once that date has passed.
- **Disposal** and a date, when a disposal date is set.
- **Disposal overdue**, when that date has passed.

Point at it to see the schedule's retention and disposition types and both dates.

## See also

- [Records management overview](overview.md)
- [Disposing of documents and folders](disposition.md)
- [Cutoff dates](cutoff.md)
- [Folder properties](../library/folder-properties.md)
- [The properties panel](../metadata/properties-panel.md)
