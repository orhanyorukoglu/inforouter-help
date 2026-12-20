---
v9_status: reviewed
help_id: my-work.home
---

# Home

Home is your own page in the Document Library. It shows what is late, the tasks waiting on you, your counts at a glance, and shortcuts to the things you most often come to do.

infoRouter opens Home when you sign in. To come back to it from anywhere, click the infoRouter logo at the top left.

!!! note
    Guests have no Home. When you are signed in as a guest, the logo takes you to the Document Library instead.

<!-- screenshot: home-overview | Home for a user with tasks: greeting, overdue banner, My work, Highlights, At a glance and Common actions cards -->

## The top of the page

The page greets you by your first name (**Hello, …**) and shows:

- **Last login**: when you signed in before this time.
- **Current time**: the time on your computer.

If infoRouter does not know your previous sign-in yet, **Last login** shows **—**. It fills in from your next visit in this browser.

## Overdue tasks

When any of your tasks are past their due date, a red banner at the top says **Start with your overdue tasks**, with how many are late and how many more are due today. Click **Review overdue tasks** to see the list on the Tasks page.

## My work

The **My work** card lists your tasks, five at a time, on three tabs:

| Tab | What it lists |
|---|---|
| **Requires my action** | Tasks waiting on you. |
| **Due today** | Tasks due today. |
| **Recently completed** | Tasks you finished. |

The number beside each tab is how many tasks it holds.

Each task shows:

| Column | What it means |
|---|---|
| **Document** | The document the task is about, with the step name under it. |
| **Library** | The library the document is in. |
| **Due** | The due date. A date shown in red has passed. On **Recently completed** this column is **Completed**, the date you finished the task. |
| **Assigned by** | Who gave you the task. |

To work on a task, click its row or **Open**. infoRouter opens the Tasks page with the task's details. When a tab holds more than five tasks, use **Previous** and **Next** to page through them. Click **Show** beside the card's title to open the Tasks page.

If your installation does not include workflows, the card is replaced by a notice saying so, and there is no overdue banner.

See [Tasks](../tasks/overview.md) for working with tasks.

## Highlights

The **Highlights** card collects what your roles in infoRouter make yours. Every user has the **For you** section. If you hold an administrative role, a section for each role follows, starting with a line on what that role is responsible for.

**For you** can show:

- **Your subscriptions**: the documents and folders you subscribe to. See [My subscriptions](subscriptions.md).
- **Your new tasks go to …**: shown while your tasks are redirected to someone else, with the period. Click it to change or remove the redirection in [your profile](profile-and-settings.md#task-redirection).
- **You're covering for …**: shown while someone else's new tasks come to you. They appear in **My work**. Click it to see the redirections in [your profile](profile-and-settings.md#task-redirection).
- **You review … documents periodically**: shown when you are the periodic reviewer of documents. Each review arrives in **My work** as a task when it falls due.

The role sections are **Library manager**, **User manager**, **Retention & disposition**, **Audit manager**, **Policy manager**, **Search & categories** and **Administration**. They link to the pages for that role's work in the Control Panel, which opens in its own browser tab. For example:

- **Libraries you manage**: click to expand the list. Each library leads to its members in the Control Panel.
- **Users**, **Activity logs**, **Disposition log**, **Schedules & source authorities**, **Library policies** and **Control Panel**.

Some rows appear only while something needs attention, such as overdue tasks in the libraries you oversee, a maintenance contract or trial licence about to end, author seats nearly all taken, or maintenance jobs that failed or are late. They are marked with a red icon, and most lead to the page where you can act on them.

## At a glance

The **At a glance** card shows your counts. Click a row to open the list it counts.

| Row | Opens |
|---|---|
| **Overdue** | Your overdue tasks. When there are any, the whole row turns red. |
| **Due today** | The Tasks page. |
| **Checked out** | [Documents checked out to you](checked-out.md). |
| **Documents** | [Documents you own](my-documents.md). |
| **Folders** | Folders you own, in the same view. |
| **Favorites** | [Your favorites](favorites.md). The count is your favorite documents plus your favorite folders. |
| **Recent** | [Documents you opened lately](recent.md). This row has no count. |

**Overdue** and **Due today** appear only if your installation includes workflows. A count infoRouter could not get shows **—**.

## Common actions

The **Common actions** card has shortcuts:

- **Open Document Library**: opens the library at the folder you were last in. That folder's name is shown on the button.
- **New Markdown document**: creates a Markdown document. See [Creating documents](../documents/creating.md).
- **New from template**: creates a document from a template. See [Templates](../templates/overview.md).
- **Upload**: uploads files. See [Uploading documents](../documents/uploading.md).
- **Create folder**: creates a folder. See [Folders](../library/folders.md).

Home is not inside a folder, so these last four first ask where to put the new item:

1. Click the shortcut. A window opens, starting at the folder you were last in.
2. Choose the folder. Except for **Create folder**, you can also click **New folder** to make a new folder there.
3. Click **Continue**.

infoRouter checks that you may add to the folder before you continue. Then the same steps follow as when you start from inside the library. For **Create folder**, enter the **Folder name** and click **Create**.

## See also

- [Tasks](../tasks/overview.md)
- [My documents](my-documents.md)
- [Checked-out documents](checked-out.md)
- [My subscriptions](subscriptions.md)
