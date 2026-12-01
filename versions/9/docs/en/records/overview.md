---
v9_status: reviewed
help_id: records.overview
---

# Retention and disposition

A retention and disposition schedule says how long records are kept and what happens to them when that time is up. infoRouter uses these schedules to keep the records that must be kept, and to dispose of the ones that are no longer needed, on time and in the same way every time.

This page is for records managers. It shows where the records features are in the Document Library and who does what.

!!! note "Compliance"
    Retention and disposition belong to infoRouter's **Compliance** feature. When the installation is not licensed for it, the records commands are greyed out. Hover over one to see the reason: **Compliance is not part of this infoRouter installation**. A document's **Retention** tab then shows **Compliance is not active on this server** where the schedule would be.

## Who does what

| Task | Where |
|---|---|
| Define the schedules and their source authorities | Control Panel, **Retention Schedules** page |
| Put documents and folders on a schedule, set cutoff dates and periodic reviews, dispose | Document Library, **Advanced** menu |
| See an item's schedule and dates | Document Library, the item's **Retention** tab |

Members of the **[R&D Managers]** group hold the **Retention & disposition manager** role. Their job, as the Document Library's Home describes it: "You keep the retention schedules, freeze records on hold and dispose of what is due. The daily disposition job sends its tasks to this group." See [Users and roles](../admin/users-and-roles.md).

## The records commands

Select one or more documents or folders, open the **Advanced** menu and look in the **Records** section:

| Command | What it does | Shortcut |
|---|---|---|
| **Retention schedule** | Puts the selection on a schedule, or takes it off. See [Retention schedules](retention.md). | ++alt+r++ |
| **Cutoff date** | Closes the selection to change from a given date. See [Cutoff dates](cutoff.md). | ++alt+o++ |
| **Expiration date** | Sets when documents expire. See [Expiration](../documents/expiration.md). | ++alt+x++ |
| **Periodic review** | Sets up a periodic (ISO) review. See [Periodic review](periodic-review.md). | ++alt+i++ |
| **Dispose** | Permanently removes items that are on a schedule. See [Disposing of documents and folders](disposition.md). | ++alt+s++ |

All five are greyed out until something is selected. **Expiration date** works without the Compliance feature; the other four need it.

## See an item's schedule

Open the document's or folder's properties and click the **Retention** tab (see [Properties panel](../metadata/properties-panel.md)). The tab is not shown to guests.

**A document.** The **Retention & disposition** card shows the dates infoRouter worked out for it, **Retain until** and **Disposition date**, and what the schedule says. Only the rows the schedule fills in are shown:

- **Schedule**, **Reference #**, **Authority** and **Records series**
- **Retention** and **Retention trigger**: how long the document is kept, and from when
- **Disposition** and **Disposition trigger**: what happens afterwards, and when
- **Transfer agency** or **Transfer folder**, when the schedule hands records on
- **Reference URL**, a link to the schedule's source

Below them, a line says who applied the schedule and when.

**A folder.** The **Retention & disposition** card shows the **Schedule**, **Retain until** and **Disposition date**. A value that is not set shows **—**. The card also has **Set schedule…** (or **Change…** when the folder has one) and **Remove**. See [Retention schedules](retention.md).

<!-- screenshot: records-retention-tab | Document properties, Retention tab, Retention & disposition card for a document on a schedule, showing Retain until / Disposition date, Schedule, Retention, Disposition and the "Schedule applied" line -->

## A folder's status in the list

In the document list, a folder's **Status** column shows its schedule's name and where the folder stands, for example "Annual reports · Retained until Sep 25, 2026":

| Status | Meaning |
|---|---|
| **Retained until** *date* | The retention period is still running. |
| **Retention ended** | The retention period is over, and no disposal date is set. |
| **Disposal** *date* | The folder is due for disposal on that date. |
| **Disposal overdue** | The disposal date has passed. |

Point at the status to see the schedule, its retention and disposition, and the dates.

## What a schedule protects

- When versions are pruned, versions kept by a retention schedule are always preserved. See [Document versions](../documents/versions.md).
- **Dispose** works only on items that are on a schedule. Even then, infoRouter refuses an item whose retention period has not ended, or one that is frozen.

## Related topics

- [Retention schedules](retention.md)
- [Disposing of documents and folders](disposition.md)
- [Cutoff dates](cutoff.md)
- [Periodic review](periodic-review.md)
- [Classification](classification.md)
- [Archive libraries](archive-libraries.md)
- [Logs and reports](logs-and-reports.md)
