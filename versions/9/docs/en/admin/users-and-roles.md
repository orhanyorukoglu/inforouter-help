---
v9_status: reviewed
help_id: admin.users-and-roles
---

# Users and administrative roles

Administration in infoRouter is shared out through roles. The administrator can do everything. Other people can be given one part of the work: managing users, setting policies, reading the logs, keeping retention schedules, or looking after one library.

To appoint people to the roles on this page you need to be an administrator. A User Manager can also appoint library managers.

## The roles

Six roles are held by belonging to a built-in group. The seventh, library manager, is held per library.

| Role | Group | What it is for |
|---|---|---|
| **Administrator** | **[Administrators]** | Everything the other roles can do. Only administrators create libraries, property sets and document types, and appoint people to the roles. |
| **User Manager** | **[User Managers]** | Accounts and groups, library membership and library managers, and handing a leaving user's work to someone else. |
| **Policy Manager** | **[Policy Managers]** | The application settings, the password policy, and each library's policies. |
| **Audit Manager** | **[Audit Managers]** | The activity logs, and the state of the installation: its license, its server and its scheduled jobs. |
| **Retention Manager** | **[R&D Managers]** | Retention schedules, freezing records on hold, and disposing of what is due. |
| **Search & Category Administrator** | **[Search & Category Administrators]** | The saved searches every user sees. |
| **Library Manager** | none: appointed per library | The members, users and groups of the libraries they manage. |

A person can hold several roles. Their rights are then what the roles allow together.

The built-in **sysadmin** account is always an administrator and cannot be removed from **[Administrators]**.

## See which roles you hold

The Control Panel's **Home** page says who you are signed in as and what you can do from there. Below it, the **Your roles** card has one line per role you hold, saying what the role makes you responsible for. The Document Library's Home page shows the same lines.

<!-- screenshot: admin-your-roles | Control Panel Home for a user who is a Library Manager and User Manager, showing the Your roles card -->

The user menu shows your role names, for example **Library Manager · User Manager**. An administrator's menu says **Administrator**, the sysadmin account's **System administrator**, and a user without a role sees **No administrative role**.

## What each role sees in the Control Panel

The sidebar shows each person only the pages their roles allow.

### Administrator

Administrators see every page and can do everything on them. They also:

- create, change and delete libraries, property sets and document types;
- manage the **Recycle Bins**, the **Cache** and the license;
- are the only ones who can change the members of the role groups;
- are the only ones who can change an administrator's account. User Managers and library managers can see an administrator's account, but not change it, delete it or transfer its work.

### User Manager

A User Manager sees **Users** and **Global Groups**, and **Libraries**. They can:

- create, change, disable and delete users, and transfer a user's work to someone else (see [Users](users.md));
- create, change and delete global groups and change their members (see [Global groups](groups.md));
- add and remove a library's members, on the library's **Members** and **Global Groups** tabs. Those are the only tabs a User Manager sees on a library they don't otherwise manage;
- appoint and remove library managers, but never appoint themselves.

A User Manager cannot change the members of the role groups, so cannot make someone a User Manager or an administrator.

### Policy Manager

A Policy Manager sees **Libraries**, with every tab, including **Policies** (see [Library policies](library-policies.md)). Under **Settings** they see **Application Parameters**, **Password Rules**, **Email Notifications** and **Folder Columns**.

### Audit Manager

An Audit Manager sees **Activity Logs** under **Reports** (see [Audit logs](audit-logs.md)), and **Server Status**, **Maintenance Jobs**, **Warehouse** and **System Logs** under **System Monitoring**. They can open the **License Manager** to read the license, but only an administrator can change it.

### Retention Manager

A Retention Manager sees **Retention Schedules**, and **Retention and Disposition** under **Reports**, for every library (see [Retention schedules](../records/retention.md)). The role is not limited to one library.

The daily disposition job sends each disposition task to one active member of **[R&D Managers]**, or to the **sysadmin** account when the group has none.

### Search & Category Administrator

This role has no pages of its own in the Control Panel. Its members create, change and delete the saved searches that belong to no one and are shared with everyone (see [Saved searches](../search/saved-searches.md)). A personal saved search can be changed only by its owner. Administrators hold this role without being members of the group.

### Library Manager

A library manager sees **Libraries**, listing only the libraries they manage. When they manage just one, it opens straight away. On their library's page they see every tab: **Members**, **Global Groups**, **Managers**, **Library Groups**, **Access**, **Policies**, **Workflows** and **Tasks**. They also see **Workflow Activity** and **Retention and Disposition** under **Reports**, for their own libraries.

A library manager:

- manages the library's members, and the users and groups that are local to it. They cannot change global users or global groups;
- always reads the library's policies, but saves them only while **Allow library managers to edit policies** is on in **Application Parameters**;
- cannot add or remove the library's managers, not even for their own library.

## Appoint someone to a role

You need to be an administrator.

1. Click **Global Groups** in the sidebar.
2. Find the role's group, for example **[Policy Managers]**. Setting the type filter to **System** lists the built-in groups only.
3. Open the row's menu and choose **Manage members**.
4. In the **Members** window, click **Add members…**.
5. In **Add users**, tick everyone who should get the role and click the button that names the count, for example **Add 2 people**.
6. Click **Close**.

To take a role away, open the same **Members** window and click the remove button beside the person.

You can also do it from the user's side: on **Users**, open the user's menu and choose **Properties**, then go to **Global Groups** and click **Manage groups**. A role group is marked **Administrative role** in the list. Someone who isn't an administrator sees **Administrators only** beside a role group instead of a remove button, and cannot add anyone to one.

## Appoint a library manager

You need to be an administrator or a User Manager. A library manager is chosen from the library's members, so add the person as a member first (see [Library members](../library/members.md)).

1. Click **Libraries** in the sidebar and open the library.
2. Go to the **Managers** tab.
3. Click **Add manager…**.
4. In **Add managers**, pick one or more members and click the button that names the count, for example **Make 2 managers**.

The picker lists only members who aren't managers yet. A User Manager doesn't see themselves in it: only an administrator can make a User Manager the manager of a library.

To remove a manager, click the remove button beside them and confirm with **Remove manager**. Removing yourself asks **Remove yourself as manager?** and is confirmed with **Remove myself**. Unless another role covers the library, you cannot undo that yourself.

Someone who cannot change the managers sees **Only Administrators and User Managers can change a library's managers.** on the tab.

!!! note "The server has the last word"
    The Control Panel shows each role the actions it may take, but the server checks every change. A library manager's rights depend on the library, so an action allowed in one library can be refused in another. The refusal names the roles that would have been allowed.

## See also

- [Users](users.md)
- [Global groups](groups.md)
- [Library groups](local-groups.md)
- [Libraries](libraries.md)
- [Library members](../library/members.md)
- [Library policies](library-policies.md)
- [Audit logs](audit-logs.md)
- [Retention schedules](../records/retention.md)
- [Control Panel overview](overview.md)
