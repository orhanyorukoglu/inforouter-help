---
v9_status: reviewed
help_id: admin.workflow-reports
---

# Workflow activity

The **Workflow Activity** report in the Control Panel answers three questions: is work getting through, what is stuck, and who is behind. It replaces the Workflow Report and the User Due Task Report of earlier versions.

To open it, choose **Reports** > **Workflow Activity** in the Control Panel sidebar.

!!! note "Who can use it"
    An administrator sees every library. A library manager sees the libraries they manage. The report is part of the Workflow module: if the module is not active on your server, the menu item is greyed out with **Not active** and the page says why.

## Choose what to report on

Above the report, beside the tabs:

- **Library**: one library, or **All libraries** (administrators only). A library manager starts on the first library they manage.
- **Period**: **Last 7 days**, **Last 30 days**, **Last 90 days** or **Last 365 days**. The default is the last 30 days.
- The refresh button (the circular arrows) reads the figures again.

The tile and grid titles below use 30 days as an example; they follow the period you choose.

The report has three tabs: **Throughput**, **Stuck** and **People**. Every grid can be sorted by clicking a column heading, and saved with **Export** > **Export to Excel** or **Export to CSV**.

<!-- screenshot: workflow-activity-throughput | Control Panel, Reports > Workflow Activity, Throughput tab, All libraries, Last 30 days, tiles, chart and workflow grid with demo data -->

## Throughput

How many documents were sent to workflows, and how many came out, in the period.

The tiles at the top:

| Tile | What it means |
|---|---|
| **Submitted, 30 days** | Documents sent to a workflow in the period, with the change against the period before. |
| **Completed, 30 days** | Workflows that finished in the period, and what share of the submitted that is. |
| **Backlog change** | Submitted minus completed. A positive number means the backlog grew. |
| **Still open from the period** | Documents submitted in the period whose workflow has not finished. |
| **Running now** | Workflows in progress today, whenever they started. |
| **Overdue** | Workflows running longer than planned. |

If one workflow's backlog grew, a line above the tiles names it, with **Show stuck documents**.

The chart **Submitted and completed, per week** shows the last twelve weeks. Switch it to **By month** for the last twelve months. The current week or month is still running, so its bars are not final.

The grid **Workflows, last 30 days** has one row per workflow:

| Column | What it means |
|---|---|
| **Workflow** | The workflow's name. |
| **Library** | Its library. Shown with **All libraries**; it can be folded to an icon to make room. |
| **Submitted** | Documents sent to it in the period. |
| **Completed** | Runs that finished in the period. |
| **Open** | Documents submitted in the period that are still in it. |
| **Rate** | Completed as a share of submitted. |
| **Running** | Runs in progress today. |
| **Overdue** | Runs past their due date. |
| **With overdue tasks** | Runs with at least one overdue task. |
| **Planned** | The workflow's planned duration. |

From a row's menu:

- **Open the library's workflows** goes to the library's workflow definitions.
- **Show stuck documents** opens the **Stuck** tab.

If the server leaves some counts out for the period, the page says so and the totals show **—**.

## Stuck

A document is stuck as soon as one task in its workflow is past its due date: the steps after it cannot start until that task is done.

The tiles:

| Tile | What it means |
|---|---|
| **Stuck documents** | Documents with an overdue task in their workflow. |
| **Workflows with stuck documents** | How many workflows they are in. |
| **Longest wait** | How long the most overdue task is past due. |
| **Tasks waiting behind them** | Tasks in later steps that cannot start yet. |

**Bottleneck steps (overdue tasks)** lists the workflow steps holding the most overdue tasks, most first.

The grid **Stuck documents**:

| Column | What it means |
|---|---|
| **Document** | The document in the workflow. |
| **Workflow** | The workflow it is in. |
| **Library** | Shown with **All libraries**. |
| **Stuck at** | The step, for example "Step 2 of 4", and the step's name. |
| **Waiting on** | The people or groups whose tasks are overdue, and each task's name. A group carries a tag with its kind. |
| **Overdue** | How long past due, in days. Point at it to see the due date, which is in server time. |
| **Tasks behind** | Tasks in later steps waiting on this one. |

To follow up, choose **Open *name*'s tasks** from the row's menu. Only users have this entry: a group's tasks are not a user's. See [Open someone's tasks](#open-someones-tasks).

When nothing is overdue, the tab says **Nothing is stuck**.

## People

Who holds open tasks, and who is behind.

The tiles:

| Tile | What it means |
|---|---|
| **People with tasks** | People holding at least one open task. |
| **Tasks due** | Open tasks that have started, overdue ones included. |
| **Overdue** | Tasks past their due date, and what share of the due tasks that is. |
| **Not started yet** | Tasks in workflow steps not reached yet: work on its way. |
| **Reassigned, 30 days** | Tasks taken from someone and given to someone else in the period. |
| **Completed on time** | **Not available yet**. It needs the server to report finished tasks. |

If someone has overdue tasks, a line above the tiles names the person furthest behind.

The grid **Tasks by person**, most overdue first:

| Column | What it means |
|---|---|
| **Person** | The task holder. A group is tagged with its kind and has no **Open their tasks** entry. |
| **Due** | Their started open tasks. |
| **Overdue** | How many of those are past due. |
| **Oldest overdue** | How long their oldest overdue task is past due. |
| **Waiting longest** | How long their longest-waiting open task has been open. |
| **Not started** | Tasks coming to them in later steps. |
| **Reassigned** | Tasks taken from them in the period. |
| **Workflows** | The workflows their tasks belong to. |

Choose **Open their tasks** from a row's menu to see that person's tasks.

## Open someone's tasks

Tasks are worked on in the Document Library. When you choose **Open their tasks** or **Open *name*'s tasks**, the **Open their tasks?** window asks first. Click **Open tasks** to switch to the Document Library, which shows the tasks assigned to that person. To hand them to someone else, see [Reassigning tasks](../tasks/reassigning.md).

## What the report does not show yet

The server does not yet report tasks once they are finished. So completions per person, on-time rates and the actual time a workflow took are not shown. The **Planned** column is the planned duration, not the actual one.

## See also

- [Workflow definitions](workflow-definitions.md)
- [Workflows](../workflows/overview.md)
- [Tasks](../tasks/overview.md)
- [Reassigning tasks](../tasks/reassigning.md)
