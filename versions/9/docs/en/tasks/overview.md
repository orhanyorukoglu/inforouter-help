---
v9_status: reviewed
help_id: tasks.overview
---

# Tasks

A task asks someone to do something with a document: read it, comment on it, approve it, and so on. There are two kinds:

- **Task**: assigned directly on a document by another user (see [Creating tasks](creating.md)).
- **Workflow task**: assigned by a step of a workflow (see [Workflows](../workflows/overview.md)).

The **Tasks** page lists the tasks assigned to you and the tasks you assigned to others. From it you open a task to complete it, reassign tasks, change due dates and drop tasks you no longer need.

## Open the Tasks page

Any of these opens it:

- Click the **Tasks** button (the clipboard) in the top bar.
- Click **Pending tasks** under **My work** in the library rail. The number beside it counts your pending tasks.
- On your home page, click the title of the **My work** card, or **Review overdue tasks** in the banner that appears when you have overdue tasks. That button opens the list filtered to overdue tasks.

Tasks are part of the Workflow module. If your installation is not licensed for it, the button and the **Pending tasks** row are greyed out, and hovering over them says why.

The arrow at the top left takes you back to where you came from.

<!-- screenshot: tasks-page | Tasks page with the Filters panel open on the left, Assigned to me selected, about ten tasks of mixed status and priority, one row expanded to show Instructions and Details -->

## Tasks assigned to you, by you, or supervised by you

The three buttons at the top right switch the list:

- **Assigned to me**: tasks you have to do. The **Assigned by** column shows who gave you each one.
- **Assigned by me**: tasks you gave to others. The **Assigned to** column shows who holds each one. A task assigned to a group or a role says so.
- **Supervised by me**: workflow tasks you supervise, whoever holds them. The **Assigned to** column shows who holds each one. You also supervise every task you assign directly; those are under **Assigned by me**.

The choice is kept in the page's address, so a reload or a shared link opens the same list.

When a task reached someone through another user's task redirection, the name is followed by **(for** *name***)**, the person it was originally for.

Going away? Click **Task redirection** at the top of the page to send your new tasks to someone else. It opens the **Task redirection** section of your profile; see [Your profile and settings](../my-work/profile-and-settings.md#task-redirection).

The number beside the **Tasks** heading is how many tasks match the current filters.

## The task list

| Column | What it shows |
|---|---|
| **Document** | The task's document. Click its name to open the document. A lock on the icon means the document is checked out; hover to see to whom. A paperclip and a number mean the task has attachments. |
| **Document ID** | The document's number. |
| **Workflow** | The workflow the task belongs to, for workflow tasks. Hover to see the step. |
| **Due date** | When the task is due. Shown in red when the task is past due. |
| **Start date** | When the task was assigned. |
| **Finished on** | When the task ended. Shown only when the list can include finished tasks. |
| **Status** | Where the task stands: **Pending**, **In progress**, **Not started**, **Overdue**, **Completed**, **Reassigned**, **Dropped** or **Due date changed**. A task past its due date shows **Overdue**. |
| **Assigned by** / **Assigned to** | Who gave you the task, or who holds it. |
| **Library** | The library the document is in. |
| **Approval** | The approval result of a workflow task, or **—**. |
| **Priority** | **Low**, **Normal**, **High** or **Urgent**. |

Some columns step aside when they would say nothing new: **Workflow** and **Approval** are hidden when you filter on **Task** only, **Library** when you filter on one library, and **Priority** when you filter on one priority.

To sort, click a column heading; click it again to reverse the order. **Approval** cannot be sorted. Drag the edge of a heading to make a column wider or narrower.

### See a task's instructions and details

Click the arrow at the start of a row. The row opens to show:

- **Instructions**: the full instructions the task was given, or **No instructions were given.**
- **Details**: whichever of these the task has: **Assignee**, **Supervisor**, **Forwarded from**, **Can start from**, **Reminder**, **Deadline**, **Version**, **Attachments** and **On completion**.

### Pages

Below the list, **Rows** sets how many tasks a page shows (10, 20, 50 or 100). **First**, **Previous**, **Next** and **Last** move between pages.

## Filter the list

The **Filters** panel sits to the left of the list. Every filter applies as soon as you choose it.

| Filter | Choices |
|---|---|
| **Due date** | **All**, **In the next 3 days**, **In the next 10 days**, **In the next 20 days**, **In the next 30 days**, **Last month**, **Last week**, **Yesterday**, **Today**, **Tomorrow**, **This week**, **Next week**, **This month**, **Next month** |
| **Task status** | **All**, **Pending**, **Overdue tasks**, **Completed tasks**, **Not started**, **Reassigned**, **Dropped** |
| **Task type** | **All**, **Task**, **Workflow task** |
| **Priority** | **All**, **Low**, **Normal**, **High**, **Urgent** |
| **Document type** | **All**, or one of your document types |
| **Library** | **All**, or one of your libraries |
| **Workflow** | **All**, or one of the workflows of your libraries, including ones no longer active |

The page opens on **Pending** tasks. Click **Clear filters** to show everything again. To make room for the list, click **Hide the task filters** at the top of the panel; **Show the task filters** brings it back. A number on the folded panel counts the filters in use. Your browser remembers whether you left the panel open.

On a phone, tap **Filters** above the list instead, choose, and tap **Done**.

## What you can do with a task

Click the ☰ button at the start of a row:

| Action | What it does |
|---|---|
| **Open task** | Opens the task in the side pane, where you complete it. See [Completing tasks](completing.md). |
| **Document properties** | Shows the document's properties in the side pane. |
| **Check out** | Checks out the document. Shown when nobody has it checked out. See [Checking documents out and in](../documents/check-out-and-check-in.md). |
| **Check in** | Uploads the new version of a document you have checked out. |
| **Undo checkout** | Releases your check-out without a new version. |
| **Send to** | E-mails a link to the task's document, with a subject and message. See [Send documents by e-mail](../documents/overview.md#send-documents-by-e-mail). |
| **Go to folder** | Opens the folder that holds the document. |
| **Reassign task** | Hands the task to someone else. See [Reassigning tasks](reassigning.md). |
| **Drop task** | Cancels the task. Only for tasks assigned directly on a document. |

**Check out** and **Check in** are not offered for e-mail messages, whose content can't be changed, nor on a phone.

While a task is open in the side pane, clicking another row opens that row's task instead.

## Work on several tasks at once

Tick the box at the start of each row, or the box in the heading row to select every task on the page. A bar appears above the list:

- **Reassign task** / **Reassign tasks**: see [Reassigning tasks](reassigning.md).
- **Change due date**: moves the due date of the selected tasks. Tasks that are no longer active (completed, dropped, reassigned or archived) are skipped.
- **Drop task** / **Drop tasks**: shown when the selection includes tasks assigned directly on a document. Workflow tasks in the selection are skipped.
- **Clear selection**: unticks everything.

## Drop a task

Dropping cancels a task that is no longer needed. It works only for tasks assigned directly on a document: **Workflow tasks can't be dropped — only ad-hoc tasks.** A workflow task ends through its workflow.

1. Click the ☰ button on the task's row and choose **Drop task**, or select several tasks and click **Drop tasks**.
2. Confirm with **Drop task** (or **Drop** *n* **tasks**).

!!! warning "This cannot be undone"
    A dropped task cannot be restored.

If some tasks could not be dropped, the window lists them with the reason.

## See also

- [Creating tasks](creating.md)
- [Completing tasks](completing.md)
- [Reassigning tasks](reassigning.md)
- [Workflows](../workflows/overview.md)
- [Home](../my-work/home.md)
- [Notifications](../notifications/overview.md)
