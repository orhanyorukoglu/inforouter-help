---
v9_status: reviewed
help_id: admin.users
---

# Users

Everyone who signs in to infoRouter needs a user account. You create, change, disable and delete accounts on the **Users** page of the Control Panel.

To open the **Users** page you need to be an administrator or a User Manager. See [Users and administrative roles](users-and-roles.md).

## Kinds of user

| Kind | What it means |
|---|---|
| **Author** | A regular account. What it can do in each library depends on the rights it is given there. |
| **Read-only user** | An account that can only read. You choose **Author** or **Read-only user** as the **User type** when you create the account, and can change it later. |
| **Local user** | An account that belongs to one library only. It can't be added to another library or to a global group. Local users are created on a library's **Members** tab with **Create local user**, not on the **Users** page. See [Library members](../library/members.md). |

An account that is not local is shown as **Global User** in its properties.

## The Users page

Click **Users** in the sidebar. The page lists every user, a page at a time, with:

| Column | What it means |
|---|---|
| (dots) | A violet dot marks a **Local user (one library only)**. A blue dot marks a **Read-only user**. The legend above the list explains them. |
| **Username** | The name the user signs in with. Click it to open the user's properties. |
| **First name**, **Last name**, **Email** | The person's details. |
| **Status** | **Enabled** or **Disabled**. |
| **Last sign-in** | When the user last signed in, coloured by how long ago: within the last week, within the last month, one to three months ago, or more than three months ago. **Never** means the user has never signed in. Hover a date for the exact time. |
| **Sign-in source** | Where the user signs in: **infoRouter**, or another authority set up on the server. |

Click a column heading to sort by it, and again to reverse the order. The list remembers the sort in this browser.

Narrow the list with the boxes above it: **Username**, **First name**, **Last name**, **Email**, **Sign-in source**, the library list (**All libraries**, **In no library**), and the status list (**All statuses**, **Enabled**, **Disabled**). **In no library** shows the users who belong to no library, neither themselves nor through a group: they can sign in but reach nothing. The role groups do not count. The clear button (**Clear filters**) empties them all.

Choose how many rows to show at the foot of the list, and move between pages there.

<!-- screenshot: admin-users | Control Panel, Users page with a dozen demo users, one local and one read-only user visible, no filters -->

## Create a user

1. Click **Create user**.
2. Under **Sign-in**, fill in:
    - **Username**: the name the user signs in with. When you leave the field, infoRouter checks whether the name is taken, and says by whom.
    - **Password**: the user's first password. Leave it empty to let the user set one from an email. A password or an email address is required.
    - **Sign-in source**: **infoRouter**, or another authority set up on the server (see [Authentication and password rules](authentication.md)).
    - **User type**: **Author** or **Read-only user**.
3. Under **Person**, fill in **First name**, **Last name**, **Email address** and, if you like, **Mobile number**. Write the mobile number in international format, starting with **+** and the country code, for example **+15551234567**.
4. Click **Create user**.

**Username**, **First name** and **Last name** are required.

<!-- screenshot: admin-users-create | Control Panel, Create user window filled in with a demo user -->

### Give the new user memberships

A new user can sign in, but is a member of no library or group yet. The window then shows **User created** and asks how the user should get memberships:

- **Add memberships manually**: click **Continue** to open the user's properties at **Library Memberships**, and add libraries, global groups and library groups one by one.
- **Clone another user**: click **Continue**, then choose a user who already has the right memberships under **Copy memberships from**. Tick the memberships to add and click **Add** (for example **Add 3 memberships**). When it is done you can **Create another**, **Open properties** or click **Done**.

Click **Done** on the first screen to leave the memberships for later.

## Clone memberships onto an existing user

1. In the user's row, open the menu (☰) and choose **Clone memberships…**.
2. Under **Copy memberships from**, choose the user to copy from.
3. Tick the memberships to add, and click **Add**.

Cloning lists the libraries the other user is a member of and their global and library groups, administrative roles included. Roles start unticked. Rights are not copied: a new library membership gets the Library Members right only. Anything already in place is skipped.

## Open a user's properties

Click the username, or choose **Properties** from the row's menu. The **User properties** window has these sections:

| Section | What it holds |
|---|---|
| **Profile** | Name, contact details, account type and status. Click **Edit** to change the **First name**, **Last name**, **Email**, **Mobile number**, **Sign-in source**, **Account status** or **User type**, then **Save**. It also shows the **Username**, **User ID**, **Library** (or **Global User**), **Last sign-in**, **Last password change** and the user's **Preferences**. |
| **Roles** | Administrative roles, the libraries this user manages and their workflow roles. |
| **Library Memberships** | The libraries this user is a member of. A library can carry the marks **Archived**, **Hidden** and **Public**. |
| **Global Groups** | The global groups this user belongs to. |
| **Library Groups** | The groups within libraries that this user belongs to. |
| **Owned Documents & Folders** | Documents and folders this user owns, with the date each was **Modified** (documents) or **Created** (folders) and a **Status** column (see below). |
| **Checked Out Docs** | Documents this user has checked out and not yet checked in, with the date each was checked out. |
| **Authored Documents** | Documents this user created, with the date each was created and last modified, its **Owner** and its **Status** (see below). |
| **Subscriptions** | Documents and folders this user is notified about when they change. |
| **Favorites** | Documents and folders this user marked as favorites. Choose **Documents** or **Folders** in the list at the top. Each row shows its **Path**, **Modified** (documents) or **Created** (folders) date and **Status**. |
| **View Log** | Documents this user has viewed. |
| **Tasks** | This user's workflow tasks, counted as **Open tasks**, **Not started**, **Due today**, **Due this week** and **Overdue**, and **Assigned to others**. |
| **Task Redirection** | Send this user's workflow tasks to someone else for a while. |
| **Change Password** | Set a new password for this user. |
| **Send Welcome Email** | Email this user their account details and how to sign in. |
| **Ownership Transfer** | Hand this user's ownership, memberships and roles to another user. |

In **Owned Documents & Folders**, **Authored Documents** and **Favorites**, **Status** shows what sets an item apart: its classification, **Cut off** with the date, **Checked out by** with the user's name, or **Shortcut**. An ordinary item shows a dash.

In **Custom Properties**, a property row shows who set it and when, and where its review stands, for example **Set by Alicia Chen on Sep 25, 2026 · Review: …**, when infoRouter has that information.

In **Task Redirection**, the start and end dates show the calendar day in your own time zone.

**Tasks** and **Task Redirection** are shown only when the Workflow module is active.

A User Manager who is neither an administrator nor a library manager sees **Library Groups** and the activity and workflow sections greyed out (**For administrators and library managers**).

**Change Password** is greyed out for a user who signs in through another authority: that authority keeps the password. Changing a user's password signs them out everywhere. They need to sign in again in every browser and app, and reconnect any drive mapped to infoRouter. Documents they are editing in Word or Excel can no longer be saved back to infoRouter, so ask them to save and close those first.

**Send welcome email** needs the mail server to be set up. See [Email settings](email-settings.md).

## Transfer a user's work to someone else

Before someone leaves, hand their work to another user:

1. Open the user's properties and choose **Ownership Transfer**.
2. Choose the **New owner**.
3. Tick what to move: **Library memberships**, **Group memberships**, **Library management roles**, **Permission assignments**, **Workflow roles**, **Existing tasks** (open tasks only), **ISO review**, **Checked out documents**, **Folder ownerships**, **Document ownerships**, **Document subscriptions**, **Folder subscriptions**, **Document expiration notices**. Each shows how many there are.
4. Confirm with **Transfer** (for example **Transfer 4 items**).

!!! warning
    A transfer can't be moved back automatically.

## Enable or disable a user

In the user's row, open the menu (☰) and choose **Disable**, or **Enable** for a disabled user. The **Status** column shows the new status. You can also change **Account status** in the user's **Profile**.

## Delete a user

1. In the user's row, open the menu (☰) and choose **Delete**.
2. The **Delete user?** window lists what the user still has: documents and folders owned, documents checked out, open tasks assigned, workflow roles and libraries they manage. Hand these to someone else first, or they are left without an owner. **Transfer ownership first** takes you to the user's **Ownership Transfer**.
3. Click **Delete user**. If **User delete** is on in the password re-prompt actions (see [Authentication](authentication.md)), infoRouter may ask for your password first.

!!! warning "This can't be undone"
    A deleted user can't be brought back.

## Work on several users at once

Tick the users in the list (the box in the heading ticks every user on the page). A bar appears at the foot of the screen with:

- **Enable** and **Disable**.
- **Delete**: asks for your password at most once for all of them, when the password re-prompt asks for it. Nothing the users own is handed over: use **Ownership Transfer** in each user's properties first.
- **Add to library**: choose the **Action** (**Add to library** or **Remove from library**) and **Select library**. Administrators also choose the **Right in the library**; otherwise the new members get the right of all library members. Click **Add Users** or **Remove Users**.
- **Add to group**: choose the **Action** (**Add to group** or **Remove from group**), the **Group type** (**Global groups** or one library's groups) and **Select group**, then click **Add Users** or **Remove Users**. Only administrators can add users to the role groups.

Local users are skipped when they are added to another library, to a global group or to another library's groups. The window says how many will be skipped.

## Users who have never signed in

Click **Never signed in** to list every user who has never signed in to infoRouter. Click **Close** when you are done.

## Export users

1. Click **Export**.
2. Choose what to export:
    - with users ticked: those users, as **Excel (.xlsx)** or **CSV**;
    - otherwise **Visible users**, the page on screen, as **Excel** or **CSV**, or **All users** (or **All users matching the filters**) as **Excel**.

The file has the columns UserName, FirstName, LastName, Email, MobileNumber, Library, Enabled, ReadOnlyUser, AuthenticationAuthority, LastLogonDate and LastPasswordChangeDate. It can be imported again.

## Import users

1. Click **Import**. The **Import Users** window lists the columns the file needs. Click **Download template** for a file to fill in.
2. Click **Choose file** and pick an Excel (.xlsx) or CSV file.
3. Check the rows in the **Import users** window. Rows that can't be imported are listed under **Rows not imported**.
4. Leave **Update existing users** off to skip rows whose username already exists. Turn it on to give those accounts the row's libraries and groups, and to disable them if the row says Enabled=No.
5. Click **Import** (for example **Import 12 users**).

| Column | Required | Notes |
|---|---|---|
| UserName | Yes | |
| FirstName | Yes | |
| LastName | Yes | |
| Email | Yes | |
| LibraryMemberships | | Libraries to add them to, separated by \|. Also read from a "Library" column. |
| Groups | | Global groups to add them to, separated by \|. |
| Enabled | | Yes or No (also true/false, 1/0, Y/N). Blank means Yes. |
| ReadOnlyUser | | Yes or No (also true/false, 1/0, Y/N). Blank means No. |
| AuthenticationAuthority | | Blank means infoRouter. |
| Password | | Blank: no password is set. |

Write column names without spaces, as shown. When the import finishes, each row shows its result. If some rows failed, click **Download error report** for a list.

To bring in users from a directory instead, see [LDAP](ldap.md).

## See also

- [Users and administrative roles](users-and-roles.md)
- [Global groups](groups.md)
- [Library members](../library/members.md)
- [Authentication and password rules](authentication.md)
- [LDAP](ldap.md)
