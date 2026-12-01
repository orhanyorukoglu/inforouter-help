---
v9_status: reviewed
help_id: admin.workflow-definitions
---

# Workflow definitions

A workflow definition is the route a document takes through review and approval: its steps, the tasks inside each step, who does them and by when. People send documents to a workflow in the Document Library (see [Sending a document to a workflow](../workflows/sending-to-workflow.md)). You build the definitions in the Control Panel.

To build workflows you need one of these roles (see [Users and roles](users-and-roles.md)):

- **Administrator**: the **Workflows** page in the sidebar lists the workflows of every library.
- **Library Manager**: the **Workflows** tab on the page of each library you manage (see [Libraries](libraries.md)). It has the same buttons and menus, for that library's workflows only.

Workflows are an add-on module. When the Workflow module is not licensed, or the maintenance contract has lapsed, **Workflows** is greyed out in the sidebar with a **Not active** badge and the page says why. Nothing you defined is deleted.

<!-- screenshot: admin-workflows | Workflows page with the summary tiles and a few workflows in the grid, one Inactive, one with the No supervisor pill -->

## The Workflows page

At the top, three tiles count the **Total workflows**, the **Active** ones and the **Libraries with workflows**.

The grid lists each workflow with:

| Column | What it shows |
|---|---|
| **Workflow name** | The name. A workflow nobody oversees has a **No supervisor** pill and a **Set supervisor** link. |
| **Library** | The library the workflow belongs to. Shown while **All libraries** is chosen. |
| **Active folder** | The folder the workflow is available from. |
| **Status** | **Active** or **Inactive**. Documents go through a workflow only while it is active. |

On a library's **Workflows** tab the grid also shows each workflow's **Pending**, **Completed** and **Overdue** work and its **Completion rate**.

Click a column heading to sort by it. To narrow the list, use the library box, the status box (**All**, **Active**, **Inactive**), the supervisor box (**Any supervisor**, **No supervisor**), or type in **Search workflows…**. The search matches the workflow name, the library and the active folder.

Each row has a menu at its right with **View**, **Workflow settings**, **Edit Steps & Tasks**, **Copy**, **Activate** or **Deactivate**, and **Delete**.

**Activity report** opens the Workflow Activity report (see [Workflow reports](workflow-reports.md)).

## How a workflow runs

A workflow is made of steps, and each step holds one or more tasks.

- Steps run one after another: a step starts when the one before it ends.
- The tasks inside a step all start together, and the step ends when every one of them is complete.

Building a workflow takes three stages, which the designer shows as a checklist until the workflow is active: **Add steps**, **Add tasks with assignees**, **Activate**.

## Create a workflow

1. Click **Create workflow**.
2. Choose the **Library**. On a library's **Workflows** tab it is already that library.
3. Enter a **Workflow name**. It can be up to 32 characters, using letters, digits, spaces, hyphens and underscores.
4. Optionally, fill in:
    - **Active folder path**: click **Browse** and choose the folder the workflow is available from. It must be in the workflow's own library. Left empty, it is the library's root folder.
    - **On end move to folder**: click **Browse** and choose a folder. Documents move there when the workflow completes.
    - **On-end event URL**: a web address infoRouter calls when the workflow ends (see [On-end event URL](#on-end-event-url)).
    - **Hide workflow**: takes the workflow off the list people choose from when they submit a document. It can still be started by an integration through the API.
    - **Supervisor**: by default the library's manager, or the built-in administrator (**sysadmin**) if the library has none. Click **Select…** to choose someone else, or **Use the default** to go back.
5. Click **Create**.

The new workflow has no steps yet, so the designer opens next.

## Design the steps and tasks

To open the designer for an existing workflow, choose **Edit Steps & Tasks** from its menu.

<!-- screenshot: admin-workflow-designer | Workflow designer with three steps, one expanded to show its tasks, and the task panel open on the right -->

The top bar shows the workflow's name, its status, its library and its active folder. **Workflow settings** opens the workflow's own settings (see [Change a workflow's settings](#change-a-workflows-settings)).

!!! note "Active workflows can't be changed"
    infoRouter refuses changes to an active workflow. When you change one, the **Workflow is active** window offers **Deactivate and continue**. Until you activate it again, documents aren't routed through it, and the designer reminds you with an **Activate workflow** button.

### Add a step

1. Type a name in the **New step name…** box at the bottom, for example Review.
2. To move the step's documents to a folder when the step starts, click **Move documents when this step starts**, then **Browse**.
3. Click **Add step**, or press Enter.

Steps are numbered in the order you add them. infoRouter can't reorder steps.

Beside each step:

- The pencil (**Rename step**) changes the **Step name** and **When this step starts, move documents to**. Leave the folder empty to keep documents where they are. The change applies to documents submitted after you save.
- The bin (**Delete step**) deletes the step and its tasks. The steps after it move up one.

### Add a task

1. Click a step to expand it, then click **Add task**. The task panel opens beside the steps.
2. Fill in the sections below.
3. Click **Save task**.

To change a task, click it in its step. To delete it, open it and click **Delete**.

**Task details**

- **Task name**: required.
- **Instructions**: what the assignees should do. Required.

**Assignment**

Add the people who do the task. **Assigned** shows them, with a cross to remove each one.

- **Users**: click **Select users…** and tick the users in the **Choose assignees** window. The library's members are suggested first.
- **Groups**: click a group to add it. Groups are marked **Global** or **Library**.
- **Special Roles**: **Document owner** or **Document submitter**. These are filled in per document when it is submitted. If that can't be worked out, the system administrator gets the task.

Tasks in the first step may be left without assignees: the person who submits a document then chooses who does them. Every task after the first step must have assignees.

**Rules**

- **Who must complete it**:
    - **Everyone**: everyone is assigned and everyone must complete.
    - **Whoever is first**: everyone is assigned, and the first to complete closes the others' tasks.
    - **One person, picked by infoRouter**: the task goes to the assignee with the fewest open tasks.
- **Priority**: **None**, **Low**, **Normal**, **High** or **Urgent**.

**Task requirements**

What the assignee must do before the task can be completed:

| Group | Requirements |
|---|---|
| **Document actions** | **Edit document**, **Add comments**, **Add attachment** (optionally limited to file extensions such as pdf, docx), **Transfer document** |
| **Review & approval** | **Approve or reject**, **ISO review**, **SOX review** |
| **Reading** | **Read latest version**, **Read published version** |
| **Lifecycle** | **Archive document**, **Dispose document** |
| **Classification** | **Downgrade**, **Declassify** |
| **Other** | **Add a custom property**, then choose the property set to fill in (see [Property sets](property-sets.md)). **Attach form**, then choose the form template the assignee fills in (see [Form templates](form-templates.md)). |

**Timing**

- **Due after**: a number of days and hours.
- **Can be started**: days and hours before it's due.
- **Reminder**: days and hours before it's due.

**Notifications and supervisor**

- **Supervisor**: click **Select…** to choose the person who is notified before the task is due and can act on it. The library's managers are suggested first.
- **Tell the person who assigned it when it's done**.
- **Notify supervisor**: a number of **days before due date** or **days after due date**.

**Permissions**

- **Grant permission**: **None**, **Read**, **Change** or **Full control**. While the assignee has the task open, their access to the document is raised to this right. It ends when the task is completed, dropped or reassigned. It never overrides an explicit No Access, and a read-only user stays at Read.
- What the assignee may change on the running workflow: **Edit document**, **Change due date**, **Postpone**, **Change priority**, **Edit next step**, **Edit all steps**.

If you leave the designer or open another task with unsaved changes, infoRouter asks first: **Keep editing** or **Discard changes**.

## Activate a workflow

A workflow can be activated once it has at least one step, every step has a task, and every task after the first step has assignees.

Click **Activate workflow** in the designer's checklist, or choose **Activate** from the workflow's menu on the **Workflows** page. If anything is missing, infoRouter says what.

If tasks in the first step have no assignees, infoRouter asks **Activate without first-step assignees?** Confirm with **Activate workflow** if the submitter should choose them.

To stop documents being sent to a workflow, choose **Deactivate** from its menu. Its definition is kept.

## Change a workflow's settings

Choose **Workflow settings** from the workflow's menu, or click **Workflow settings** in the designer. The window shows the **Workflow Definition ID** and these settings:

- **Workflow name**
- **Active folder path** and **On end move to folder**: click **Browse** to choose, or the cross to clear.
- **On-end event URL**
- **Hide workflow**
- **Active**
- **Supervisor users**: click **Select…** to choose one or more users.
- **Supervisor groups**: click **Select…** to choose from the library's groups.

Supervisors can see and manage every running instance of the workflow. At least one supervisor user or group is required.

Click **Save changes**. It stays unavailable until you change something.

### On-end event URL

When the workflow ends, for any reason, infoRouter sends a POST with JSON to this address: WorkflowId, WorkflowDefId, FinishDate, FinishStatus (Approved, Rejected, NoResult or Stop), DocumentId and FinishedWithTaskId. Only an HTTP 200 answer counts as success. A failure is logged and not retried. Running workflows keep the address they started with.

## View a workflow

Choose **View** from the workflow's menu. It shows the workflow's library, active folder, supervisors (by name) and on-end folder, and its steps and tasks on two tabs: **Steps** and **Diagram**.

## Copy a workflow

1. Choose **Copy** from the workflow's menu.
2. Enter a **New workflow name**. infoRouter suggests the name followed by Copy.
3. Choose the **Target library**. The workflow's own library is marked **(source)**.
4. Click **Copy workflow**.

The steps and tasks are copied with it, and so are its supervisors. In the same library the copy also keeps the active folder, the on-end folder and each step's on-start folder. A copy in another library gets that library's root as its active folder, no on-end folder and no on-start folders. Supervisor groups of the source library can't supervise a workflow in another library, so they are left out, and infoRouter says how many.

If the copy fails partway, infoRouter says so. The new workflow exists but is incomplete: finish it in the designer or delete it.

## Delete a workflow

1. Choose **Delete** from the workflow's menu.
2. Confirm.

Its steps and tasks are deleted with it. An active workflow is deactivated first.

## Export and import

**Export** saves the workflows in the grid, as filtered, to **Export to Excel** or **Export to CSV**. The Excel file has a second sheet with every workflow's steps and tasks.

**Import** creates workflows from an Excel (.xlsx) file in the same format. infoRouter first explains what the file must hold, then lists the workflows, steps and tasks it found before importing them. On a library's **Workflows** tab, imported workflows go into that library.

## See also

- [Workflows](../workflows/overview.md)
- [Sending a document to a workflow](../workflows/sending-to-workflow.md)
- [Completing tasks](../tasks/completing.md)
- [Workflow reports](workflow-reports.md)
- [Libraries](libraries.md)
