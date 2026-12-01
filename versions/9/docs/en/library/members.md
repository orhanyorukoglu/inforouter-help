---
v9_status: reviewed
help_id: library.members
---

# Library members

Only members can see a library. A user is a member directly, or through a global group that is a member: everyone in that group is a member too.

Being a member only lets you see the library. What you can do inside it is set on the library's access list (see [Access lists](../security/access-lists.md)). A member without an entry of their own on the access list gets the right on the **All library members** entry.

You see your memberships in the Document Library. Members are added and removed in the Control Panel.

## See which libraries you belong to

1. Open your user menu and choose **My profile**.
2. Click **Library memberships**.

The list shows **Libraries you have access to**, each marked **Member**, with the count at the top. If you belong to none, it says **Not a member of any libraries**. You can't change this list yourself: it is **Managed by your administrator**.

<!-- screenshot: profile-library-memberships | My profile dialog, Library memberships section listing three demo libraries with the Member badge -->

## Getting access to a library

If you can't do something in a folder, its rights flyout tells you whom to ask: **For more access, ask** followed by the managers of the library. A manager with an e-mail address is a link that starts a message to them. When the library has no manager to name, it says **ask your administrator**.

## Members on an access list

Only library members can be given rights in a library. On a folder's or document's access list:

- **Add user** offers the library's members who are not on the list yet.
- **All library members** is one entry that covers every member with no entry of their own. Under the list, infoRouter says how many members it covers. If the entry has been removed, **Add all library members** puts it back.

See [Access lists](../security/access-lists.md).

## Adding and removing members (Control Panel)

Administrators, Policy Managers and a library's own managers manage its members. A User Manager can manage membership too, but not what members can do.

In the Control Panel, open the library and go to its **Members** tab. Global groups that are members are on the **Global Groups** tab.

**To add users:**

1. On the **Members** tab, click **Add member**.
2. In the **Add members** window, pick the users. Users who already belong are marked **Already a member**.
3. Administrators also choose the **Right in the library** the new members get. **Same as all library members** gives them no entry of their own, so they get the **All library members** right.
4. Click **Add**, for example **Add 2 people**.

The **Members** tab lists each member's **Last sign-in** (**Never** when they have not signed in) and tags a read-only account **Read-only**. On the **Global Groups** tab, each group is tagged **Global** or **Library**, the second for a group that belongs to one library.

**To add global groups:** on the **Global Groups** tab, click **Add global groups**, pick the groups and click **Add**, for example **Add 2 groups**.

**To remove members:** select them and click **Remove**, which shows how many are selected, for example **Remove (3)**. Confirm with **Remove member** (or **Remove 3 members**). Removed members lose access to the library's documents.

For the full Control Panel procedures, see [Libraries](../admin/libraries.md), [Groups](../admin/groups.md) and [Users and roles](../admin/users-and-roles.md).

## See also

- [Libraries](libraries.md)
- [Access lists](../security/access-lists.md)
- [Profile and settings](../my-work/profile-and-settings.md)
