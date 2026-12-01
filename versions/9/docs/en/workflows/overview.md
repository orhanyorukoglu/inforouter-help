---
v9_status: reviewed
help_id: workflows.overview
---

# Workflows

A workflow takes a document through a review or approval process that has been set up in advance. The process is divided into steps, and each step has one or more tasks assigned to people. A step starts when the one before it ends. When the last step is done, the workflow is finished.

Workflows are defined by an administrator in the Control Panel and attached to folders (see [Workflow definitions](../admin/workflow-definitions.md)). You send a document to one of the workflows available in its folder (see [Sending a document to a workflow](sending-to-workflow.md)). The people assigned to a step receive tasks, which they complete from their task list (see [Completing tasks](../tasks/completing.md)).

Some workflows have **supervisors**: users or groups who oversee the workflow. A workflow can also move the document to another folder when it finishes.

## See which workflows a folder offers

1. Open the folder.
2. From the **Advanced** menu, choose **Show workflows**.

The **Workflow definitions** window lists the workflows defined for this location. For each one it can show:

- **Submitter chooses the first-step assignees**: the workflow names nobody for its first step, so whoever sends a document to it picks those people.
- **Supervised by**: its supervisors.
- **When finished, moves to**: the folder the document goes to when the workflow ends.
- **When finished, notifies**: an address the server informs when the workflow ends.
- **Inactive**: the workflow exists but documents can't be sent to it.

If the folder has no workflows, the window says **No workflows defined for this location.** Click **OK** to close it.

When a document has no tasks or workflows, its **Tasks & workflows** tab also lists the workflows active in its folder, under **Workflow active in this folder** or **Workflows active in this folder**, and offers **Send to workflow**. If there are none, it says **No workflows are active in this folder, so this document can't be sent to one.**

## Follow a document through its workflow

Open the document and go to its **Tasks & workflows** tab. Each workflow the document has been through, running or finished, is shown with:

- its name and a line with **Submitted by**, **Started**, and **Due** (while it is running) or **Finished**;
- **Supervisors**, if it has any;
- its steps, as **Step 1**, **Step 2** and so on, each with its tasks, who they are assigned to, and their status.

The step that is under way is highlighted, and turns red if one of its tasks is overdue. Steps not reached yet are dimmed, and their tasks show as **Upcoming**.

<!-- screenshot: workflows-tasks-tab | Tasks & workflows tab of a document with a running workflow: run summary line, one finished step, the active step highlighted, a future step dimmed -->

## Workflow status on the General tab

The **Workflow status** card on the document's **General** tab shows the **Approval status**, the **Current workflow**, the **Current step number** and the **Current step name**. Below them are three buttons, available while a workflow is running:

- **Workflow details** opens a window with the running workflow: **Workflow**, **Status**, **Started**, **Due**, **Submitted by**, **Supervisors**, **Supervisor groups** and **On completion**, a **Steps** list and the **Open tasks** of the current step. Each step line gives its number and name, its status, and when it started, is due and finished, where those dates are set. A step that moves the document to another folder when it starts says so. If no workflow is running, it says **No workflow is running on this document.**
- **Stop workflow** stops the workflow. Whether you may stop it is checked when you click.
- **Remove workflow** removes the current workflow from the document, after you confirm with **Remove workflow**. This cannot be undone.

Sending a document and stopping a workflow are covered in [Sending a document to a workflow](sending-to-workflow.md).

## Workflows and your licence

Workflows are a licensed module. If your installation does not include it, the workflow windows open but explain that the feature is not available. If it is read-only, you can still see which workflows a folder offers, but you can't send documents to them.

## See also

- [Sending a document to a workflow](sending-to-workflow.md)
- [Tasks](../tasks/overview.md)
- [Completing tasks](../tasks/completing.md)
- [Workflow definitions](../admin/workflow-definitions.md)
- [Workflow reports](../admin/workflow-reports.md)
