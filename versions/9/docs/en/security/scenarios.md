---
v9_status: reviewed
help_id: security.scenarios
---

# Security scenarios

This page walks through setting up security for a new library, from the people to the folders, and ends with a few common situations. Each step links to the page that explains it in full.

Some steps are done in the Control Panel by an administrator or a library manager. The rest are done in the Document Library by anyone with **Full Control** of the folder or document.

## Setting up a new library

### 1. Users and global groups (Control Panel)

Users are created in the Control Panel. Global groups gather users from across infoRouter. Add a global group to a library and everyone in it becomes a member of that library. See [Users](../admin/users.md) and [Groups](../admin/groups.md).

### 2. The library and its members (Control Panel)

Only members can see a library. In the Control Panel, open the library:

| Tab | What you set there |
|---|---|
| **Members** | The users who are members. |
| **Global Groups** | The global groups that are members: everyone in them is a member too. |
| **Managers** | Who administers the library: its members, access list and policies. Only a member of the library can be made a manager. |
| **Library Groups** | Groups that belong to this library and are used only inside it, to give several members the same rights on the access list. |
| **Access** | What members can do in the library's top folder. |

See [Libraries](../admin/libraries.md), [Library members](../library/members.md) and [Library groups](../admin/local-groups.md).

### 3. Folders (Document Library)

Create the folder structure inside the library. Plan it around who needs what: a folder is the natural place to give a team its own rights, because everything in it follows the folder's security unless you change that. See [Folders](../library/folders.md).

### 4. Folder security (Document Library)

Open each top folder's **Security** tab, click **Edit**, and set who may do what. Subfolders and documents follow it. See [Access lists](access-lists.md) and [Security inheritance](inheritance.md).

### 5. Document security, only where needed (Document Library)

Most documents should follow their folder. Give a document a list of its own only when it must differ from the folder. The **Security** tab then shows **Custom security**.

## Good practice

- **Give rights to groups, not to people.** When someone changes role, change their group membership and their access follows. Use **Add group** on the access list; it offers the library's own groups (**Library Group**) and the global groups that are members (**Global Group**).
- **Decide what the All library members entry gives.** Every member without an entry of their own gets its permission. Remove the entry, and those members have no access to the item.
- **Give the least permission that does the job.** Only **Full Control** lets someone change who has access to an item.
- **Keep custom security rare.** Set security on folders and let what is in them inherit. To see which items under a folder have a list of their own, click **View security below**.
- **Check before you replace.** **Apply to subfolders and documents** replaces the lists of everything under the folder, including those with security of their own. Read the note it shows, and click **See which**, before you save.
- **Check the result.** Ask a member of the group to open the folder and look at **What you can do in this folder** (the info button beside the folder's name). Each action is marked as allowed or not.

## Common situations

### A team that reads but does not change

Add the team's group to the folder with **Read**. If other members should not see the folder at all, set **All library members** to **No Access** or remove the entry.

### A team that files documents into a shared folder

Add the team's group with **Add & Read**: they can add documents to the folder and read what is in it. Give **Change** or **Full Control** only to the people who look after the folder.

### One confidential document in an open folder

Open the document's **Security** tab, click **Edit**, and give it a list of its own: the people who may read it, and **All library members** set to **No Access** or removed. The document now shows **Custom security**.

!!! warning
    If someone later saves the folder's list with **Apply to subfolders and documents** turned on, this document takes the folder's list again. See [Security inheritance](inheritance.md).

### Someone leaves the team

Remove them from the group in the Control Panel. Every folder and document that gives the group access stops giving it to them. If they also had entries of their own on access lists, remove those too.

### Someone outside the library needs access

Only library members can be given access. Adding a non-member to an access list does not work: the server leaves them off and infoRouter says so. Ask a library manager or your administrator to make them a member first. See [Library members](../library/members.md).

## See also

- [Security](overview.md)
- [Access lists](access-lists.md)
- [Security inheritance](inheritance.md)
- [Library members](../library/members.md)
