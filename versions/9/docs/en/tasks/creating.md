---
v9_status: reviewed
help_id: tasks.creating
---

# Creating tasks

A task asks someone to do something with a document: read it, comment on it, approve or reject it, and so on. You can assign a task directly on one or more documents. Tasks that come from a workflow step are created by the workflow instead (see [Sending a document to a workflow](../workflows/sending-to-workflow.md)).

## Open Create task

Create task works on documents, not folders. Open it in one of these ways:

- Select one or more documents and choose **Create task** from the **Tools** menu, or press **Shift+A**.
- Click the ☰ button on a document's row and choose **Create task…**.
- In the viewer pane, when a document has no tasks yet, click **Create task** in its **Tasks & workflows** card.

**Create task** is not shown when you are signed in as a guest. It is greyed out when your installation's licence does not allow new workflow work: hover over it to see why.

The **Create task** page opens with the document's name and folder at the top. With several documents selected, it lists them all: **Each assignee gets one task per document, with the same instructions and settings.**

<!-- screenshot: create-task-page | Create task page for one document: Task instructions and Assign to cards on the left, Schedule & priority and Task requirements on the right, footer with Cancel and Create task -->

## Create a task

1. Under **Task instructions**, type the **Instructions**: what the assignee needs to do. They must be at least 10 characters.
2. Under **Assign to**, choose who gets the task (see [Choose the assignee](#choose-the-assignee)).
3. Under **Schedule & priority**, set the **Priority** and the **Due date**.
4. Under **Task requirements**, choose at least one thing the assignee must do (see [Task requirements](#task-requirements)).
5. Optionally, set the [permissions](#permissions) the task gives the assignee.
6. Click **Create task**.

While something is missing, **Create task** stays greyed out and the footer says what is still needed, for example **Still needed: instructions of at least 10 characters.**

When the task is created, infoRouter confirms it (**Task assigned.**, or for example **3 tasks assigned.**) and takes you back to where you were.

If you leave the page with unsaved changes, infoRouter asks **Save this task?**

## Choose the assignee

The **Assign to** card offers three choices:

| Choice | Who gets the task |
|---|---|
| **Document owner** | The owner of the document. With several documents, each document's task goes to its own owner. This is the choice the page starts with. |
| **Specific user(s)** | The people you pick. Click **Select users**, pick them in the **Choose assignees** window, and confirm. Each person gets their own task. Remove someone by clicking the × on their name. |
| **Submitter (me)** | You. |

If infoRouter cannot match a document's owner to a known user, it says so in red (**Could not resolve "…"**). Choose **Specific user(s)** and pick the assignee yourself.

Two switches below the assignee control the e-mail notices:

- **Send task notice to assignee**: tell the assignee they have a new task. On to start with.
- **Notify me when completed**: tell you when the assignee completes the task. Off to start with.

!!! note "Task redirection"
    If an assignee has set up task redirection, infoRouter gives the task to the person they redirect to and tells you, for example **jdoe forwards tasks, so theirs went to asmith.** See [Reassigning tasks](reassigning.md).

## Schedule and priority

- **Priority**: **Low**, **Normal**, **High**, **Urgent** or **None**. The page starts with **Normal**.
- **Due date**: the date and time the task is due. It starts five working days ahead, at the end of the working day, skipping the weekends and holidays your installation lists. **Today** sets it to the end of today's working day; **+5d** puts it back to five working days ahead.
- **Start window (hrs)**: how many hours before the due date the task may be started. **0**, the default, places no limit.
- **Reminder (hrs)**: how many hours before the due date a reminder email is sent, once for the task. **0**, the default, sends none.

## Task requirements

Requirements are what the assignee must do before the task can be completed. Move the ones you want from the **Available** list to the **Selected** list. Choose at least one.

- **Add attachment**
- **Add a custom property**
- **Approve/Reject decision**
- **Archive document**
- **Attach form**
- **Declassify document**
- **Downgrade classification level**
- **Edit**
- **Provide ISO comments**
- **Provide SOX comments**
- **Provide task comments**
- **Read**
- **Read the published version**

**Provide ISO comments** and **Provide SOX comments** are part of Compliance. Without a Compliance licence, or once maintenance has expired, they are not offered and the card says why.

How the assignee meets each requirement is described in [Completing tasks](completing.md).

## Permissions

The **Permissions** card sets what the task lets the assignee do while it is open.

**Document access while the task is open** adds to the assignee's own rights on the document:

| Choice | What it means |
|---|---|
| **Not specified** | Nothing is added: the assignee works with the permissions they already have on the document. This is the choice the page starts with. |
| **Read** | The assignee can read the document while the task is open. |
| **Change** | The assignee can read and change the document while the task is open. |
| **Full control** | The assignee has full control of the document while the task is open. |

**The assignee may also**: turn on any of these, all off to start with:

- **Change due date**
- **Change task priority**
- **Change finish date**
- **Enable edit**

## If some tasks are not created

With several assignees or documents, infoRouter creates one task at a time. If the server refuses some, the page stays open and lists each one with the server's reason, for example **2 of 3 created — 1 failed**. Fix the cause and click **Retry failed** to try only those again.

## See also

- [Tasks](overview.md)
- [Completing tasks](completing.md)
- [Reassigning tasks](reassigning.md)
- [Sending a document to a workflow](../workflows/sending-to-workflow.md)
