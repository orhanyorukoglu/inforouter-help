---
v9_status: reviewed
help_id: tasks.completing
---

# Completing tasks

A task asks you to do something with a document: read it, comment on it, approve it, and so on. Some tasks come from a workflow step; others were assigned to you directly on a document. Either way, you finish a task by meeting its requirements and marking it complete.

## Open a task

Go to **Tasks** and open the task in one of these ways:

- Click the ☰ button on the task's row and choose **Open task**.
- When a task is already open in the side pane, click another row to switch to it.

You can also open a task from your home page. See [Tasks](overview.md) for the list and its filters.

The task opens in the side pane. At the top are the document's name, the task's **Instructions**, and a row of actions:

| Action | What it does |
|---|---|
| **Open document** | Opens the task's document. Opening it is what meets a **Read** requirement. |
| **Change due date** | Moves the due date. Shown as **Change finish date** once the task is completed. Available only if the task allows it; hover over the button to see why it is not. |
| **Reassign** | Hands the task to someone else. See [Reassigning tasks](reassigning.md). |
| **Create associated task** | Opens **Create task** on the same document, to ask someone else for related work. When you create the task or cancel, you come back here. See [Creating tasks](creating.md). |
| **Mark complete** | Completes the task once its requirements are met. |
| **Drop task** | Drops the task. Only for tasks assigned directly on a document: **Workflow tasks can't be dropped, only ad-hoc tasks.** |

<!-- screenshot: task-panel | Tasks page with a task open in the side pane: header with Instructions and the action row, Details card, Requirements card with one requirement done and one pending -->

## Read the task

The pane is made of cards:

- **Details**: the task's **Status**, **Approval** and **Priority**; its **Start date**, **Due date** and **Finish date**; who it is **Assigned to**, who it was **Assigned by**, and the **Supervisor** (for a task assigned directly, whoever assigned it); the **Document type**, **Supervisor notified** (for example **24 hours before it is due**), **Related task** (**Created from task #12** when the task was made from another), and what it belongs to: the **Task** and **Workflow** names, or **Assigned task** for one assigned directly, plus the **Library**. A workflow task waiting for the step before it shows the status **Upcoming**. Click the workflow name to see the whole workflow. Click the priority to change it, if the task allows.
- **Comments**: the task comment, once one has been written.
- **Requirements**: what you must do before the task can be completed.
- **Permissions**: what the task adds to your own rights on the document while it is open (**Document access**), and what it lets you change (**The assignee may**), for example **Change the due date** or **Edit the document**.
- **Attachments**: documents attached to the task.

## Meet the requirements

Each requirement in the **Requirements** card shows a clock while it is pending and a check mark once it is met. The ones you are most likely to see:

| Requirement | How to meet it |
|---|---|
| **Read** | Open the latest version of the document with **Open document**. The row then shows **Read** followed by the date and time you read it. A read from any earlier time counts too. |
| **Read the published version** | Open the published version of the document. |
| **Provide task comments** | Click **Add** on the row, write your comment in the **Task comment** window (up to 255 characters) and click **Save comment**. |
| **Provide ISO comments** | Click **Add**, write your comment in the **ISO review comment** window and click **Submit ISO comment**. This also updates the document's ISO review date. |
| **Provide SOX comments** | Click **Add**, write your comment in the **SOX compliance comment** window and click **Submit SOX comment**. |

!!! warning "SOX comments are permanent"
    A SOX compliance comment cannot be edited or deleted once saved.

Other requirements, such as **Approve/Reject decision**, **Add attachment**, **Add a custom property** or **Edit**, have no button in the card. Carry them out on the document, then come back to the task.

ISO and SOX comments need the Compliance module. Without it, the row says why and offers no **Add** button.

If infoRouter cannot check whether you have read the document, the reason is shown on the requirement's row and it stays pending.

To ask infoRouter again which requirements are still open, click **Recheck** at the top of the card.

## Complete the task

1. Click **Mark complete**.
2. infoRouter checks the requirements first. If any is still open, a notice says what is missing (or **Complete all pending requirements before completing this task.**) and the task stays open. If the check fails for another reason, the server's message is shown as an error instead.
3. When everything is met, the task is completed and you see **Task completed successfully**. Your task comment, if you wrote one, is recorded with the completion.

You do not need to start a task before completing it: **Mark complete** starts it for you if it has not been started.

A task that is **Completed**, **Dropped**, **Reassigned** or **Archived** is over. Its actions are no longer offered, but you can still read it.

If your administrator has infoRouter ask for your password again before you approve or reject a task, the **Confirm your password** window opens first. See [When infoRouter asks for your password again](../get-started/signing-in.md#when-inforouter-asks-for-your-password-again).

## Attach a document to a task

The task's assignee and the workflow's supervisor can attach documents while the task is active.

1. In the **Attachments** card, click **Attach**.
2. In **Select a document to attach**, choose the document and click **Attach**.

To remove one, click the **×** beside it (**Detach from this task**) and confirm with **Detach**. The document itself is not affected.

Click an attachment's name to open it.

## See also

- [Tasks](overview.md)
- [Creating tasks](creating.md)
- [Reassigning tasks](reassigning.md)
- [Workflows](../workflows/overview.md)
- [Checking documents out and in](../documents/check-out-and-check-in.md)
