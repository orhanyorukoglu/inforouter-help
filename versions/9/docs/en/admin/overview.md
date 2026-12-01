---
v9_status: reviewed
help_id: admin.overview
---

# The Control Panel

The Control Panel is where infoRouter is administered: users and groups, libraries, property sets, document types, workflows, retention schedules, logs, server settings and the license. It is a separate app from the Document Library, and you need an administrative role to use it.

Most of the work is done by the administrator. The administrator can hand parts of it to other people through administrative roles: User Manager, Policy Manager, Audit Manager, Retention Manager and library manager. Each role sees only the pages it is allowed to use. See [Users and administrative roles](users-and-roles.md) for the roles and how to appoint people to them.

## Open the Control Panel

In the Document Library, click the **Control Panel** button (the gear) in the top bar. It is not offered on a phone.

You are already signed in: the Document Library, the Control Panel and Portals share one sign-in. The same buttons in the Control Panel's top bar take you back to the **Document Library** or to **Portals**.

If your account has no administrative role, the Control Panel says so: "Your account has no administrative role, so there's nothing for you here." Ask an administrator if you need one. A link takes you back to the Document Library.

!!! note "Search & Category Administrators"
    Membership of **[Search & Category Administrators]** alone does not open the Control Panel. That role's work, publishing saved searches, is done in the Document Library.

<!-- screenshot: cp-overview-home | Control Panel signed in as an administrator: sidebar expanded, Home page with Next steps, Your roles and Health -->

## The screen

- **The top bar** shows the infoRouter logo (click it for **Home**), the name of the company the server is licensed to (click it for **About infoRouter**), the buttons for the other apps, and your name.
- **Your name** opens a menu with your role, **Feedback**, **About infoRouter**, **Dark theme** and **Sign out**.
- **The sidebar** lists the pages. Click a heading such as **Reports** to open its group; opening one group closes the others. Click **Collapse** at the foot of the sidebar to shrink it to icons, and again to expand it. The bug button beside it sends feedback (see [Sending feedback](../get-started/sending-feedback.md)).

On a small screen the sidebar opens from the menu button in the top bar, and the most used pages you can open are shown along the bottom.

## Home

**Home** is the first page after you sign in.

For administrators it shows:

- **Next steps**: what needs your attention, or "Nothing needs your attention right now."
- **Your roles**: one line per role you hold, saying what it makes you responsible for.
- **Health**: the server's **Version** (with **Up to date** or **Update available**), who it is **Licensed to**, and the state of **Maintenance**.
- **Quick actions**: links to the pages used most.

Two of the **Next steps** concern people and seats:

- **n of n licensed users in use**: compares the **Author seats in use** with the author seats the license allows. Readers count only when they outnumber the reader seats.
- **n library members can't open documents**: members whose right in a library is below Read. The note names the library with most of them and says which right they have and where it comes from: **from their own entry**, **from a group's entry**, **from the Library Members entry** or **with no entry that gives them one**. For example: "3 have List from the Library Members entry". The **Review** button opens that library's members.

For the other roles it shows a sentence naming your roles and what you can do with them, **Your roles**, **Quick actions** and, for library managers, **Libraries you manage** with each library's **Documents**, **Folders**, **Checked out** and **Storage**.

## License Manager

**License Manager** (under **License**) shows the license installed on the server. Authors and readers are licensed separately, so its seat figures are:

- **Author seats** and **Reader seats**: what the license allows.
- **Authors** and **Readers**: the accounts of each kind.
- **Author seats in use**: the **Authors**, plus any **Readers** beyond the reader seats. This is the number checked against **Author seats**.

It also shows whether **infoRouter Connect** is **Licensed** or **Not licensed**, next to Workflow, Compliance and Anonymous access. A figure the server doesn't send shows a dash.

## What is in the sidebar

You see only the entries your roles open. Administrators see every entry.

| Entry | What it is for | Who sees it |
|---|---|---|
| **Home** | The landing page. | Everyone |
| **Users** | User accounts. See [Users](users.md). | Administrator, User Manager |
| **Global Groups** | Groups that span all libraries. See [Global groups](groups.md). | Administrator, User Manager |
| **Libraries** | Libraries, and on each library's page its members, groups, managers, policies and workflows. See [Libraries](libraries.md). | Administrator, User Manager, Policy Manager, library manager |
| **Property Sets** | Custom property sets. See [Property sets](property-sets.md). | Administrator |
| **Document Types** | Document types. See [Document types](document-types.md). | Administrator |
| **Form Designer** | Listed, but not available yet. | Administrator |
| **Workflows** | Workflow definitions. See [Workflow definitions](workflow-definitions.md). | Administrator |
| **Retention Schedules** | Retention schedules and source authorities. See [Retention](../records/retention.md). | Administrator, Retention Manager |
| **infoRouter Connect** | The infoRouter Connect add-on. See [infoRouter Connect](../integrations/inforouter-connect.md). | Administrator |
| **Recycle Bins** | **System Recycle Bin**, **Users' Recycle Bins** and **Find Deleted Items**. See [Recycle bins](recycle-bin.md). | Administrator |
| **Reports** | **Workflow Activity** (see [Workflow reports](workflow-reports.md)) | Administrator, library manager |
| | **Retention and Disposition** | Administrator, Retention Manager, library manager |
| | **Activity Logs** (see [Audit logs](audit-logs.md)) | Administrator, Audit Manager |
| | **Library Statistics** | Administrator |
| | **ISO Periodic Reviews** (see [Periodic review](../records/periodic-review.md)) | Administrator |
| **System Monitoring** | **Server Status**, **Maintenance Jobs**, **Warehouse** (see [Warehouse](warehouse.md)) and **System Logs** | Administrator, Audit Manager |
| | **Server Alerts** | Administrator |
| **Settings** | **Application Parameters** (see [Settings](settings.md)) and **Email Notifications** (see [Email settings](email-settings.md)) | Administrator, Policy Manager |
| | **Password Rules** (see [Authentication](authentication.md)) and **Folder Columns** | Administrator, Policy Manager |
| | **Sign-In Methods**, **Mail Server**, **Content Search**, **MIME Types** (see [MIME types](mime-types.md)), **Tags** (see [Tags](tags.md)), **Integrations** (see [Custom menus](../integrations/custom-menus.md)) and **Cache** | Administrator |
| **License** | **License Manager** | Administrator, Audit Manager |
| | **License Agreement** | Everyone |
| **About infoRouter** | Version and license details. | Everyone |

A library manager sees only the libraries they manage. A library manager of a single library goes straight to that library's page from **Libraries**.

If you open the address of a page your roles don't cover, the Control Panel shows "You don't have access to this page" with **Go to Home** and a link to the Document Library.

## Add-on modules

Workflow, Compliance and infoRouter Connect are licensed separately. When one is not part of your installation, or your maintenance contract ended more than 45 days ago, its entries stay in the sidebar, greyed, with a **Not active** label: **Workflows** and **Workflow Activity** (Workflow); **Retention Schedules**, **Retention and Disposition** and **ISO Periodic Reviews** (Compliance); **infoRouter Connect**. Point at the entry to see why. Its page says which of the two it is. Nothing already defined is deleted; when maintenance has ended, renewing turns the module back on as it was.

## See also

- [Users and administrative roles](users-and-roles.md)
- [Signing in](../get-started/signing-in.md)
- [Libraries](libraries.md)
