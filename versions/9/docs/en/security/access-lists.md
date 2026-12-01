---
v9_status: reviewed
help_id: security.access-lists
---

# Access lists

Every folder and document has an access list. It names the users and groups who may reach the item, and gives each one a permission level. You see and change it on the item's **Security** tab.

Guests don't have a **Security** tab.

## Open the access list

**For a folder:**

- Open the folder's row menu (☰) and choose **Security**, or
- Select the folder and choose **Tools** > **Folder security**. With no folder selected, this opens the security of the folder you are in.

The keyboard shortcut is ++shift+y++ (see [Keyboard shortcuts](../get-started/keyboard-shortcuts.md)).

**For a document:** open the document's properties and choose the **Security** tab.

<!-- screenshot: security-tab | Security tab of a folder in the viewer pane, read-only, showing the Inherited security badge, Applied by, View security below, View change log and a list with All library members, a user and a group -->

If you may not see a folder's access list, the server's reason is shown on a **Your access** card instead, with what you may do in that folder.

## What the list shows

At the top:

- **Inherited security** or **Custom security**. Inherited means the item takes its list from the folder above it. Custom means it has a list of its own. See [Security inheritance](inheritance.md).
- **Applied by** and the date: who last set this list, and when.
- **View security below** (folders only): which subfolders and documents under this folder have security of their own.
- **View change log**: the earlier versions of this list.

Then the entries, one row each, with **Name**, **Type** and **Permission**. **Type** is one of:

| Type | Who it covers |
|---|---|
| **User** | One person. |
| **Group** | Everyone in that group. |
| **Library members** | The **All library members** entry: every member of the library who has no entry of their own. |
| **Anonymous** | Guests. |

A note above the list says how many library members (users or groups) have no entry of their own. With an **All library members** entry, they get its permission. Without one, they have no access to the item.

A list with no entries says **No access list entries**.

## Permission levels

Folders and documents offer different levels.

| Folder | Document |
|---|---|
| **No Access** | **No Access** |
| **List** | |
| **Read** | **Read** |
| **Add** | |
| **Add & Read** | |
| **Change** | **Change** |
| **Full Control** | **Full Control** |

For what each level allows, see [Security](overview.md).

## Change the access list

You need the right to change the item's security. Without it, **Edit** is greyed out; point at it to see the server's reason.

1. On the **Security** tab, click **Edit**. The list opens in a larger window, ready to edit.
2. Make your changes:
    - **Change a permission:** pick a new level in the entry's **Permission** box.
    - **Remove an entry:** click **Remove** (−) at the end of its row. The **Anonymous** entry can't be removed.
    - **Add people or groups:** see below.
3. Folders only: tick **Apply to subfolders and documents** to give everything under the folder this list too (see below).
4. Click **Save changes**.

infoRouter confirms with **Access list saved.** **Cancel** leaves the list as it was. If you close the window or open another item with unsaved changes, infoRouter asks **Discard your changes to the access list?** first.

!!! note "Only library members can be given access"
    You can add only users and groups that are members of the library. If the server leaves someone off when it saves, infoRouter says so: **Saved, but** *name* **could not be given access: only members of the library can.** See [Library members](../library/members.md).

### Add users

1. Click **Add user**.
2. In **Add users to the access list**, choose the **Permission** they start with. It is **Read** unless you change it.
3. Pick one or more people. The list shows the library's members who have no entry yet. A **Read-only user** tag marks accounts that can read and download but not add or change, and a library's name marks a local user who belongs to that library only.
4. Click **Add 1 person** (or **Add** *n* **people**).

### Add groups

1. Click **Add group**.
2. In **Add groups to the access list**, choose the **Permission** they start with.
3. Pick one or more groups. The list holds the library's own groups (**Library Group**) and the global groups that are members of the library (**Global Group**), less those already on the list. A group that is a member of no library is marked **Reaches no library**, because a right given to it reaches nobody.
4. Click **Add 1 group** (or **Add** *n* **groups**).

You can change each entry's permission afterwards in the list.

### Put back All library members

The **All library members** entry can be removed like any other. When it is gone, **Add all library members** appears beside **Add user** and **Add group**. Click it to put the entry back.

<!-- screenshot: security-edit | Security window in edit mode for a folder: Add user, Add group, a list with Permission boxes and Remove buttons, and Apply to subfolders and documents, Cancel and Save changes in the footer -->

If your administrator has infoRouter ask for your password again before this action, the **Confirm your password** window opens first. See [When infoRouter asks for your password again](../get-started/signing-in.md#when-inforouter-asks-for-your-password-again).

## Apply to subfolders and documents

Subfolders and documents that inherit the folder's security take a new list on their own. **Apply to subfolders and documents** matters for the ones that have security of their own: saving with it ticked replaces their lists with this one.

When you tick it, infoRouter counts what will change and says so before you save, for example **2 of 14 documents under this one have security of their own. Saving replaces it with this list.** Click **See which** to list them. If everything below already follows the folder, or the folder is empty, the note says so.

The box clears after each save. Ticking it again is a new decision.

## The security change log

Click **View change log** on the **Security** tab. The **Security change log** window lists the item's access list as it is now, marked **Current**, and every earlier version, newest first.

Each version shows who applied it and when, whether it was **Inherited** or **Custom**, how many items the change reached (for example **12 items**), and its entries with their permissions.

<!-- screenshot: security-change-log | Security change log window for a folder, with the Current list and two earlier versions -->

## See also

- [Security](overview.md)
- [Security inheritance](inheritance.md)
- [Library members](../library/members.md)
- [Security scenarios](scenarios.md)
