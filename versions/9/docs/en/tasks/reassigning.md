---
v9_status: reviewed
help_id: tasks.reassigning
---

# Reassigning tasks, due dates and priority

When a task should be done by someone else, or by a different date, you can change it without starting over. You can hand a task to another person, move its due date, and change its priority. All of this happens on the **Tasks** page. See [Tasks](overview.md) for the list and its filters.

## Reassign a task

You can reassign one task or several at once.

**One task.** Do one of the following:

- Click the ☰ button on the task's row and choose **Reassign task**.
- Open the task in the side pane and click **Reassign** in its row of actions (see [Completing tasks](completing.md)).

**Several tasks.** Tick the tasks in the list. The bar above the list shows how many are selected and what you can do with them. Click **Reassign task** or **Reassign tasks**.

The **Reassign task** window opens (**Reassign tasks** for several). Then:

1. Click the **Assign to** box (**Click to select a co-worker…**) and pick the person in the **Reassign the task to** window. Click **Choose assignee**.
2. Check the **New due date**. It starts at the task's current due date, or tomorrow if that has passed. If tomorrow is not a working day, it moves on to the next one. When you reassign several tasks, it starts at tomorrow.
3. For one task, change the **Instructions** if the new assignee needs different ones. When you reassign several tasks, each keeps its own instructions.
4. Leave **Send email notification** ticked to tell the new assignee by email, or clear it.
5. Click **Reassign**.

<!-- screenshot: reassign-task | Reassign task window for one task: Assign to filled with a co-worker, New due date, Instructions, Send email notification ticked -->

A message confirms who now holds the task. If the person you picked forwards their tasks to someone else (for example while they are away), the task goes to that person instead, and the message says so.

If some of several tasks could not be reassigned, the window stays open and lists each one with the reason infoRouter gave. The others are already reassigned. The task list behind the window is refreshed, so a task someone completed, dropped or reassigned in the meantime no longer shows as open; the reason says how it was closed.

In the side pane, **Reassign** is greyed out for a task that is completed, dropped or already reassigned. If your installation's licence does not allow new workflow work, reassigning is greyed out everywhere; hover over the button to see why.

## Change a task's due date

Whether you can move a task's due date depends on the task: its settings decide whether its assignee may change the due date. The task's supervisor can always change it: the workflow's supervisor for a workflow task, or whoever assigned a task given directly.

**One task.** Open the task in the side pane and click **Change due date**. If the button is greyed out, hover over it to see why.

**Several tasks.** Tick the tasks in the list and click **Change due date** in the bar above the list. Tasks that are completed, dropped or reassigned are skipped, and a message says how many.

In the **Change due date** window:

1. Set the **New due date**. It must be in the future. It starts at the task's current due date (the latest one, for several tasks), or tomorrow if that has passed.
2. Set **Allowed start (hours before due)**: how many hours before the due date the task may be started. **0** lets it start at any time.
3. Click **Save**.

If infoRouter refuses some of several tasks, the window stays open and lists them with the reason. Click **Save** again to try only those.

For a completed task the side pane offers **Change finish date** instead, to correct the date it was completed. See [Completing tasks](completing.md).

## Change a task's priority

1. Open the task in the side pane.
2. In the **Details** card, click the priority value next to **Priority**.
3. In the **Change priority** window, choose **No priority**, **Low**, **Normal**, **High** or **Urgent**.
4. Click **Save**.

The priority can be changed by the task's supervisor, and by the assignee when the task allows it. It cannot be changed once the task is completed, dropped or reassigned. If the priority is not a link, hover over it to see why.

Priority is changed one task at a time.

## See also

- [Tasks](overview.md)
- [Completing tasks](completing.md)
- [Creating tasks](creating.md)
- [Workflows](../workflows/overview.md)
