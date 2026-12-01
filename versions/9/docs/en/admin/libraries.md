---
v9_status: reviewed
help_id: admin.libraries
---

# Libraries

Libraries are the top-level containers in infoRouter. Every folder and document lives in a library. You manage them on the **Libraries** page of the Control Panel.

Only administrators (the built-in administrator and members of **[Administrators]**) can create, edit, archive and delete libraries. Other roles see the page too, with less on it:

| Role | What they see on **Libraries** |
|---|---|
| Administrator | Every library, and the **Create library** button. |
| User Manager, Policy Manager | Every library. They open a library from here but can't create, edit, archive or delete one. |
| Library manager | Only the libraries they manage. A manager of a single library goes straight to that library's page. |

See [Users and administrative roles](users-and-roles.md) for the roles.

## The Libraries page

Click **Libraries** in the sidebar. Each row shows:

| Column | What it means |
|---|---|
| **Name** | The library's name. Click it to open the library's page. Flags beside the name show its state (see below). |
| **Managers** | The library's managers. The first two are named, then a count of the rest, for example **+3**. **—** when it has none. |
| **Documents**, **Folders**, **Checked out**, **Storage** | Shown to Policy Managers and library managers who are not administrators. |

The flags beside a name:

| Flag | What it means |
|---|---|
| **Public** | Published to anonymous (guest) access. |
| **Public · not active** | Still flagged for anonymous access, but the Anonymous Access module isn't active. Members still reach the library under its security. Edit the library to switch it off. |
| **Hidden** | Not listed to users who aren't members. |
| **Archived** | Read-only: nothing in it can be changed or checked out, and it is left out of normal searches. |

To find a library, type in **Search libraries…** (it matches the name), or choose **All libraries**, **Anonymous only**, **Hidden only** or **Archived only** from the filter. Click **Name** or **Managers** to sort by that column.

<!-- screenshot: admin-libraries-list | Control Panel, Libraries page with several libraries, one flagged Public, one Hidden and one Archived, the Managers column filled -->

### Row actions

Click the menu at the end of a row:

- **Open**: the library's page.
- **Members**: the library's members. See [Library members](../library/members.md).
- **Managers**, **Access list**, **Policies**: for administrators, Policy Managers and the library's own managers. See [Library policies](library-policies.md).
- **Edit**, **Archive** or **Unarchive**, **Delete**: administrators only, described below.

### A library's page

A library's page has the tabs **Overview**, **Members**, **Global Groups**, **Managers**, **Library Groups**, **Access**, **Policies**, **Workflows** and **Tasks**. A User Manager who isn't also a manager of the library gets only **Members** and **Global Groups**. See [Library members](../library/members.md), [Library groups](local-groups.md) and [Library policies](library-policies.md).

On the **Overview** tab, the manager count says how many are disabled, for example "2 managers, 1 disabled", and the tiles **Added, last 30 days**, **Added, last 60 days** and **Added, last 90 days** count the documents added. On the **Managers** tab, each manager shows a **Disabled** mark when the account is disabled, and **Last signed in** with the date, or **Never signed in**. On the **Access** tab, a line such as **Security last changed on Sep 25, 2026 by** a user name shows when and by whom the security was last changed.

## Create a library

1. On the **Libraries** page, click **Create library**.
2. Enter the **Name** (up to 100 characters). It is required.
3. Optionally choose a **Template** (see [Start from another library](#start-from-another-library)). Leave it at **None — an empty library** for an empty one.
4. Optionally enter a **Welcome message** (up to 500 characters).
5. Set the switches:
    - **Anonymous Access**: allow anonymous users to access this library. Unavailable while the Anonymous Access module isn't active; the reason is shown under the switch.
    - **Hidden**: hide this library from the library list.
    - **Archive**: make the library read-only from the start. See [Archive a library](#archive-or-unarchive-a-library).
6. Click **Create library**.

<!-- screenshot: admin-libraries-create | Create library window with a name entered, Template set to None — an empty library, all switches off -->

The window then shows **Library created** with **Next: add its members**. Nobody can see the library until it has members. Click **Add global groups** to add groups (everyone in a group becomes a member at once), **Add members** to add people one by one, or **Done** to finish later. See [Library members](../library/members.md).

If the library is created but can't be archived, infoRouter says so in the server's words. The library stays; archive it later from its menu.

### Start from another library

Choosing a library as the **Template** copies its policies, rules, folder tree and access lists into the new one. Retention schedules, workflows and local users are not copied. The template's **Welcome message**, **Hidden** and **Anonymous Access** settings are filled in for you to keep or change. **Anonymous Access** is turned on only while the Anonymous Access module is active.

Two more switches appear:

| Switch | On | Off |
|---|---|---|
| **Copy members** | Members, managers and library groups come across. | You will be the only member and manager. |
| **Copy documents** | Every document, with all its versions. | The folder tree only, with no documents. |

The **Form Templates** library is not offered as a template.

If some of the template's items could not be copied, the library is still created and infoRouter warns **Library "…" created, but not everything was copied**, with the server's explanation.

## Edit a library

1. In the library's row, open the menu and choose **Edit**.
2. Change what you need in **Edit library**:
    - **Name**: click the pencil (**Edit name**) to rename the library. A note shows the old and new names. Click the cross (**Cancel rename**) to keep the old name.
    - **Welcome message**.
    - **Anonymous Access**, **Hidden**, **Archive**.
3. Click **Save changes**. It stays unavailable until something has changed.

While the Anonymous Access module isn't active, **Anonymous Access** can't be turned on, but a library that still has it can always have it turned off.

If anonymous access is on for the server and this is the only library published to it, turning **Anonymous Access** off asks first (**No public library would remain**). Choose **Turn off anyway** or **Keep public**. The **Form Templates** library does not count as a public library: it is public only so that forms render.

!!! note "Anonymous access with nothing to open"
    When the server accepts anonymous visitors but no library other than **Form Templates** is published to them, the **Libraries** page shows **Anonymous access is on, but no library is published to it**.

## Library Statistics

**Library Statistics** (under **Reports**) lists each library with its documents, folders, **Member users**, **Member groups**, **Checked out**, workflows and storage. Click a heading to sort by it.

## Archive or unarchive a library

An archived library is read-only: nothing in it can be changed or checked out, and it is left out of normal searches.

1. In the library's row, open the menu and choose **Archive** (or **Unarchive** for an archived library).
2. Confirm with **Archive** or **Unarchive**.

You can also use the **Archive** switch in **Edit library**.

A library can't be archived until everything in it is checked in. If documents are checked out, the window says how many. See also [Archive libraries](../records/archive-libraries.md).

## Delete a library

1. In the library's row, open the menu and choose **Delete**.
2. The **Delete library?** window says how many documents and folders go with it. They do not pass through the recycle bin.
3. Type the library's name to confirm.
4. Click **Delete library**.

!!! warning "This can't be undone"
    Deleting a library removes everything in it permanently.

If the server refuses the delete, its reason is shown.

## See also

- [Library members](../library/members.md)
- [Library policies](library-policies.md)
- [Library groups](local-groups.md)
- [Global groups](groups.md)
- [Archive libraries](../records/archive-libraries.md)
- [Users and administrative roles](users-and-roles.md)
