---
v9_status: reviewed
help_id: admin.groups
---

# Global groups

A user group gathers users so you can give them access together. Instead of adding people to a library one by one, you add a group, and everyone in it becomes a member of that library.

To manage global groups you need to be an administrator or a User Manager. Only administrators can change the members of the role groups (see [System groups](#system-groups) below).

## Kinds of group

| Kind | Where it lives | Where you manage it |
|---|---|---|
| **Global group** | On the whole server. It belongs to no single library and can be a member of any number of libraries. | **Global Groups** in the Control Panel sidebar. This page. |
| **Library group** | Inside one library, used only there to give several members the same rights on the access list. | The library's **Library Groups** tab. See [Library groups](local-groups.md). |
| **System group** | On the whole server. Built in, with names in square brackets, such as **[Administrators]**. The role groups make their members administrators, User Managers and so on. | Listed on **Global Groups** with the type **System**. See [Users and administrative roles](users-and-roles.md). |

## The Global Groups page

Click **Global Groups** in the sidebar. The page lists every global group on the server, with:

| Column | What it means |
|---|---|
| **Group name** | The group's name. |
| **Type** | **System** for a built-in group, **Custom** for one created here. |
| **Show members** | An open eye when members can see who else is in the group, a crossed-out eye when they can't. |
| **Members** | How many users are in the group. An empty group shows **No members**; click it to add some. |
| **In libraries** | In how many libraries the group is a member. **No library** when it is none: its members reach no library through the group. A role group shows only the number: its role works without a library. |

In the **Members** window, a member whose account is disabled carries a **Disabled** mark.

Narrow the list with the type filter (**All**, **System**, **Custom**) and the **Search groups…** box. Click a column heading to sort by it.

**Export** saves the list as shown to an Excel file. The file has a **Group Definitions** sheet with a **Group Name** column, so it can be imported again.

<!-- screenshot: admin-global-groups | Control Panel, Global Groups page with a few custom groups and the system groups, filter set to All -->

## Create a global group

1. Click **Create global group**.
2. Enter the **Group name**.
3. Tick **Show members publicly** if members may see who else is in the group.
4. Click **Create group**.

A new group is in no library yet, so it gives its members access to nothing. The window says so and offers:

- **Add to libraries**: opens **Library memberships**, a list of every library. Tick a library to add the group to it, untick to remove it. Each change is made at once. Click **Done** when finished.
- **Create another**: start a new group.
- **Done**: close the window.

## Add or remove members

1. Open the group's row menu (☰) and choose **Manage members**.
2. The **Members** window lists who is in the group. **Search members…** filters that list.
3. To add people, click **Add members…**, tick everyone to add in the user picker, and confirm. People already in the group are skipped. Local users can't be picked: a local user can't join a global group. In the picker, a read-only account is tagged **Read-only user**, and a local user shows the library it belongs to.
4. To remove someone, click the remove button beside their name (**Remove from group**). It takes effect at once.
5. Click **Close**.

You can also add a user to global groups from the user's side: open the user on the **Users** page and go to their **Global Groups** section. See [Users](users.md).

## Add groups to a library

1. Open the group's row menu (☰) and choose **Add to library**. To add several groups at once, tick them in the list and click **Add to library** in the bar at the bottom of the page.
2. Choose the **Library**.
3. Administrators also choose the **Right in the library**:
    - **Same as all library members**: the group gets no line of its own on the library's access list, so its members get the right on the **All library members** line.
    - **List**, **Read**, **Add**, **Add & Read**, **Change** or **Full Control**: the group gets its own line on the library's access list with that right. Folders with their own access list keep it.
4. Click **Assign**.

Everyone in the group is then a member of the library. The library's own page lists the groups that are members on its **Global Groups** tab. See [Library members](../library/members.md) and [Access lists](../security/access-lists.md).

## Rename a group or change who sees its members

1. Open the group's row menu (☰) and choose **Edit**.
2. Change the **Group name**, or turn **Show members** on or off (allow members to see other group members).
3. Click **Save changes**. The button stays inactive until something has changed.

System groups can't be edited.

## Delete groups

1. Open the group's row menu (☰) and choose **Delete**. To delete several, tick them in the list and click **Delete selected** in the bar at the bottom of the page.
2. Confirm.

Deleting a group is permanent. Its members keep their accounts, but lose any access they had through the group.

System groups can't be selected or deleted.

## Import global groups from Excel

**Import** creates many groups at once from an Excel file (.xlsx only). Click **Import**: a window first shows what the file must hold. **Download template** saves a template file to fill in; **Choose file** opens your file.

| Sheet | Column | Required | What it holds |
|---|---|---|---|
| **Group Definitions** | **Group Name** | Yes | The group's name. |
| | **Library Access** | No | Libraries the group becomes a member of, separated by `\|`, for example `Finance\|Shared Docs`. A name that matches no library is reported; the group is still created. |
| **Group Members** (optional) | **Group Name** | Yes | A group listed on **Group Definitions**. |
| | **UserName** | Yes | The user to add. |

After you choose the file, **Import global groups** lists the groups found. Untick any you don't want, choose whether to **Also import** the memberships from the **Group Members** sheet, and click the import button (for example **Import 3 groups**). The window then shows the result for each group.

- A group that already exists gets the library links and members added.
- Imported groups are created with **Show members** off.
- A local user listed on **Group Members** is not added: a local user can't join a global group.

## System groups

The system groups have names in square brackets. The role groups among them are **[Administrators]**, **[Audit Managers]**, **[Policy Managers]**, **[User Managers]**, **[R&D Managers]** and **[Search & Category Administrators]**. Adding someone to one of them gives that person the role. What each role may do is on [Users and administrative roles](users-and-roles.md).

On the **Global Groups** page, a system group's row menu offers only **Manage members**. Only administrators can change the members of a role group; a User Manager sees **Only administrators can change this role's members** instead.

## See also

- [Users](users.md)
- [Library groups](local-groups.md)
- [Users and administrative roles](users-and-roles.md)
- [Library members](../library/members.md)
- [Access lists](../security/access-lists.md)
