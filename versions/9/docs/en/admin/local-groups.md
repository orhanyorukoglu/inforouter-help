---
v9_status: reviewed
help_id: admin.local-groups
---

# Library groups

A library group belongs to one library and is used only inside it. Its purpose is to give several members of that library the same rights on the library's access list. A group that can be a member of any number of libraries is a global group instead (see [Global groups](groups.md)).

Library groups are managed in the Control Panel by the library's managers. Administrators and Policy Managers can manage them too. User Managers cannot: they manage who belongs to a library, not what members can do there.

## Library groups and global groups

| | Library group | Global group |
|---|---|---|
| **Where it lives** | Inside one library | On the whole server |
| **Who can be in it** | Members of that library | Any user |
| **Where you manage it** | The library's **Library Groups** tab | **Global Groups** in the sidebar |

## Open a library's groups

1. Click **Libraries** in the sidebar.
2. Click the library's name, or choose **Open** from its row's menu. If you manage only one library, the Control Panel opens it straight away.
3. Click the **Library Groups** tab.

The tab lists the library's own groups. Global groups that are members of the library are on the **Global Groups** tab next to it.

Administrators can also click **Library groups** on the Control Panel's home page. That page shows the groups of the library chosen in **Groups in**, and lists both the library's own groups and the global groups that are members of it.

<!-- screenshot: admin-library-groups-tab | A library's page in the Control Panel with the Library Groups tab open, listing three library groups with member counts -->

Each group shows:

| Column | What it means |
|---|---|
| **Group name** | The group's name. |
| **Show members** | An open eye when members can see who else is in the group, a crossed-out eye when they can't. |
| **Members** | How many users are in the group. An empty group shows **No members**; click it to add some. |

When a library has more than five groups, a **Search groups…** box appears above the list.

## Create a library group

1. On the **Library Groups** tab, click **Create library group**.
2. Enter a **Group name** (up to 64 characters). The **Library** is filled in for you.
3. Turn **Show members** on or off. When it is on, members can see the other members of the group.
4. Click **Create group**.

A new group has no members. Add them as described below.

## Add and remove members

1. Click the group's **No members** badge, or choose **Manage members** from its row's menu.
2. In the **Members** window, click **Add members…**.
3. In the **Add users** window, pick the users and click the button that confirms them, for example **Add 3 people**. The picker offers only members of the library who are not in the group yet, so a user must first be a member of the library (see [Library members](../library/members.md)).

A member whose account is disabled carries a **Disabled** mark.

To remove someone, click the remove button beside their name in the **Members** window. The change applies at once. Use **Search members…** to find someone in a large group. Click **Close** when you are done.

## Rename a group or change Show members

1. Choose **Edit** from the group's row menu.
2. Change the **Group name** or the **Show members** switch.
3. Click **Save changes**.

## Give a group rights

A group gets its rights from the library's access list. On the library's **Access** tab, click **Add group…** and choose the group. The picker lists the library's own groups and the global groups that are members of the library. See [Access lists](../security/access-lists.md).

## Delete a library group

1. Choose **Delete** from the group's row menu.
2. Confirm with **Delete library group**.

To delete several groups at once, tick them in the list, click **Delete** in the bar that appears at the bottom, and confirm.

!!! warning "This cannot be undone"
    The group's members keep their accounts, but lose any access they had through the group.

## Global groups in the list

On the **Library Groups** page opened from the home page, the global groups that are members of the library appear in the list too. They cannot be edited or deleted there. Their row menu offers:

- **Manage in global groups**, to open the **Global Groups** page.
- **Remove**, to take the global group out of this library. The group itself is kept.

## See also

- [Global groups](groups.md)
- [Libraries](libraries.md)
- [Library members](../library/members.md)
- [Access lists](../security/access-lists.md)
- [Users and administrative roles](users-and-roles.md)
