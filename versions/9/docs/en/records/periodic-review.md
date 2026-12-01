---
v9_status: reviewed
help_id: records.periodic-review
---

# Periodic review

A periodic review makes sure a document is looked at again on a schedule: once, or every so many days, weeks or months. When a review falls due, infoRouter gives it to the reviewer as a task, or submits the document to a workflow. Records managers use periodic reviews for ISO and similar quality standards, where every controlled document must be checked at set intervals.

Each review is recorded. The document keeps an **ISO/Periodic review log** and a **SOX review log** of the review comments filed against it.

Periodic review is part of the Compliance module. If your installation is not licensed for it, or the module is read-only, the **Periodic review** menu item is turned off and says why.

## Set a review schedule

1. In the list, select one or more documents or folders.
2. Open the **Advanced** menu and choose **Periodic review** (under **Records**).
3. In the **Set ISO / periodic review** window, leave **Action** on **Set schedule**.
4. Fill in the schedule, the assignment and the task settings (see below).
5. Click **Apply**.

<!-- screenshot: periodic-review-set | Set ISO / periodic review window for one document, Schedule set to Monthly on a day, Assignment on Create a task -->

**Folders.** When you select a folder, the schedule goes on every document in it and in its subfolders. The window first counts them and tells you, for example "Will apply to 24 documents across 1 folder and 3 subfolders."

**What happens to an existing schedule.** Applying replaces a document's review schedule; it does not add to it.

- With **one document** selected, the window opens with that document's current schedule filled in, so you change only what you need.
- With **several documents** or a folder, the window starts from the defaults, and each document's current schedule, if it has one, is replaced by what you set.

When it finishes, infoRouter tells you how many documents it updated. If some could not be updated, it says how many and gives the first reason.

### Schedule

| Setting | What it means |
|---|---|
| **Schedule** | **Once (no recurrence)**, **Every N days**, **Weekly**, **Monthly on a day** or **Monthly on the Nth weekday**. |
| **Every … days** | For **Every N days**: the number of days between reviews. |
| **Every … week(s)**, **On** | For **Weekly**: how many weeks apart, and on which day of the week. |
| **Every … month(s) on day** | For **Monthly on a day**: how many months apart, and the day of the month (1 to 31). |
| **Every … month(s) on the**, **Week** | For **Monthly on the Nth weekday**: how many months apart, then **First**, **Second**, **Third**, **Fourth** or **Last**, and the day of the week. For example, the last Friday of every third month. |
| **Start date** | The date of the first review. Required. |

### Assignment

Choose how a review reaches the reviewer:

- **Create a task**: infoRouter creates a task for the reviewer. Pick the reviewer:
    - **Document owner**: whoever owns the document when the review falls due.
    - **Submitter**.
    - **Specific user…**: click **Choose user…**, pick the person in **Choose the reviewer**, and click **Make reviewer**.

    **Instructions** are shown to the reviewer in the task.
- **Submit to workflow**: infoRouter submits the document to a workflow. Choose it from the list, which shows the active workflows of the document's library. **Instructions** are not used in this case.

### Task settings

| Setting | What it means |
|---|---|
| **Deadline (hours)** | How long the reviewer has, in hours. New schedules start at 48. |
| **Priority** | **Low**, **Normal** or **High**. |
| **Reviewer may change** | What the reviewer is allowed to change on the task: **Due date**, **Priority**, **Finish date**. |
| **Task requirements** | What the reviewer must do before the task can be completed: **Sign document**, **Edit document**, **Read latest version**, **Read published version**, **Add comment**, **Approve**, **ISO review**, **SOX review**, **Archive**, **Downgrade**, **Declassify**. New schedules start with **Read latest version** only. |

Choose **ISO review** or **SOX review** when the review must leave an entry in the document's ISO or SOX review log.

## Remove a review schedule

1. Select the documents or folders.
2. Open the **Advanced** menu and choose **Periodic review**.
3. Set **Action** to **Remove schedule**.
4. Click **Remove**.

For a folder, the schedule is removed from every document in it and in its subfolders.

## See a document's review schedule

Open the document and look at the **ISO/Periodic review** card on the **Properties** tab. It shows the **Last review date** and **Next review date**. When the document has a schedule, the card also shows:

| Row | What it means |
|---|---|
| **Review schedule** | The schedule in words, for example "Every 3 months on day 1". |
| **Scheduled next review** | When the next review falls due. |
| **Reviewer** | **Document owner**, **Submitter**, or the person's name. |
| **Assigned as** | **Task**, or the workflow the document is submitted to. |
| **Instructions**, **Deadline**, **Priority** | As set in the schedule. |
| **Reviewer may change** | What the reviewer may change on the task, or **Nothing**. |
| **Task requirements** | What the task asks for, or **None**. |

Below the rows, a line says who set the schedule and when.

If you are a periodic reviewer yourself, your Home page says so, for example "You review 3 documents periodically". Each review arrives in **My work** as a task when it falls due.

## Complete a review

A review arrives as a task (see [Completing tasks](../tasks/completing.md)) or as a workflow step (see [Sending documents to a workflow](../workflows/sending-to-workflow.md)).

When the task asks for an ISO review, its requirement opens the **ISO review comment** window. Type your comment and click **Submit ISO comment**. Submitting the comment updates the document's ISO review date.

When the task asks for a SOX review, its requirement opens the **SOX compliance comment** window. Type your comment and click **Submit SOX comment**.

!!! warning "SOX comments are permanent"
    A SOX compliance comment cannot be edited or deleted once it is saved.

## Review logs

Every ISO and SOX review comment is kept in the document's logs.

1. Open the document and go to the **Logs & reports** tab.
2. Choose **ISO/Periodic review log** or **SOX review log**.

Each entry shows who reviewed the document (**Reviewed by**), when, the version they reviewed (shown in full, for example 1.1.2), and their comment. The newest entry is first. A document with no entries says "No ISO reviews recorded for this document." (or SOX).

See [Logs and reports](logs-and-reports.md) for the other reports.

## See also

- [Records management overview](overview.md)
- [Retention schedules](retention.md)
- [Cutoff dates](cutoff.md)
- [Completing tasks](../tasks/completing.md)
