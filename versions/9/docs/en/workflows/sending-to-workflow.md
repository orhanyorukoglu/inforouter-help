---
v9_status: reviewed
help_id: workflows.sending-to-workflow
---

# Sending a document to a workflow

Sending a document to a workflow starts a review or approval process that an administrator has set up for its folder (see [Workflows](overview.md)). The people assigned to the first step get a task. You can send one document or several at once.

## Send documents to a workflow

1. Select one or more documents in the list. Folders can't be sent; deselect them first.
2. Choose **Tools › Send to workflow** (++shift+p++). For a single document you can also open its row menu and choose **Send to › Workflow…**.
3. In the **Send to workflow** window, under **Select a workflow**, click the workflow you want. If only one workflow can be chosen, it is already selected.
4. Click **Submit**.

<!-- screenshot: send-to-workflow | Send to workflow window with one document, a workflow selected, its summary lines and the First-step assignees field -->

Every selected document is sent to the same workflow. When it is done, infoRouter confirms, for example **"Budget 2027.xlsx" submitted to Approval.**

You can also start from the document itself: when a document has no tasks or workflows, its **Tasks & workflows** tab offers **Send to workflow**, which opens the same window.

### Which workflows are listed

The window lists the workflows that are active in the document's folder or in a folder above it. Workflows the administrator has hidden are not listed.

- **Inactive**: the workflow is listed but can't be chosen.
- **Needs assignees**: the workflow names nobody for its first step, so you choose who it goes to (see below).

If there are none, the window says **No workflows available for this library.**

When you select a workflow, the window can also tell you:

- **Supervised by**: the users and groups who oversee it.
- **When finished, moves to**: the folder the document goes to when the workflow ends.
- **When finished, notifies**: an address infoRouter informs when the workflow ends.

### Choose the first-step assignees

Some workflows name nobody for their first step. When you select one, the window shows **First-step assignees (required)**: "This workflow names nobody for its first step. Choose who it goes to."

1. Click **Choose users** to pick people, or **Choose groups** to pick groups. You can do both.
2. In the picker, select who should get the first step and confirm.
3. The people and groups you chose appear in the window. Click the **×** on one to remove it.

**Submit** stays unavailable until you have chosen at least one user or group. Only global groups are offered in **Choose groups**.

### If some documents could not be sent

If infoRouter refuses a document, the window stays open and shows the reason. When you sent several, it says how many went through and names each document that did not, with its reason. Only those documents are left in the window: click **Submit** again to retry them, or **Cancel** to stop.

### When the option is not available

Guests don't see **Send to workflow**. For everyone else it is unavailable when:

- nothing is selected, or the selection includes folders;
- your installation's licence does not allow starting new workflows. The window then explains why instead of listing workflows.

## Stop a workflow

You can stop a workflow that is still running on a document if you started it or are one of its supervisors.

1. Open the document's properties and find the workflow. **Stop workflow** is on the **Tasks & workflows** tab, next to the running workflow's name, and in the **Workflow status** card.
2. Click **Stop workflow**. infoRouter checks whether you may stop it:
    - If you may not, it tells you who can, for example **Only Jane Smith (who started it) or one of its supervisors can stop "Approval".**
    - If the workflow has already finished or been stopped, it tells you it **is no longer running on this document**.
3. In the **Stop workflow** window, click **Stop workflow** to confirm.

!!! warning "This cannot be undone"
    Stopping a workflow drops its remaining tasks. Their assignees, the person who started the workflow and its supervisors are notified.

## See also

- [Workflows](overview.md)
- [Completing tasks](../tasks/completing.md)
- [Creating tasks](../tasks/creating.md)
- [Tasks](../tasks/overview.md)
