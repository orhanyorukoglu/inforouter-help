---
v9_status: reviewed
help_id: security.overview
---

# Security

infoRouter decides what you may do with a folder or a document from a few things together:

- **Library membership.** Only members of a library can be given access to what is in it.
- **Access lists.** Every folder and document has a list of the users and groups who may reach it, each with a permission level.
- **Inheritance.** Most items take their access list from the folder they are in.
- **Folder rules and cutoff.** A folder can refuse some actions to everyone, whatever their permission.

The server checks every action when you ask for it. A command you may not use is greyed out; point at it to see the server's reason.

## Library members

Each library has its members: users and groups. Only members can be given access to folders and documents in the library. If you add someone to an access list who is not a member, the server leaves them off when it saves, and infoRouter tells you. See [Library members](../library/members.md).

Every access list can hold an **All library members** entry. It covers every member of the library who has no entry of their own on that list. Without it, those members have no access to the item.

## Access lists

An access list names who may reach a folder or a document. Each entry is a **User**, a **Group**, **Library members** (the **All library members** entry) or **Anonymous** (guests), and has one permission level.

Folders and documents offer different levels:

| Folder | Document |
|---|---|
| **No Access** | **No Access** |
| **List** | |
| **Read** | **Read** |
| **Add** | |
| **Add & Read** | |
| **Change** | **Change** |
| **Full Control** | **Full Control** |

Only **Full Control** lets you change who has access to an item.

You see an item's access list on its **Security** tab. To read it, change it, or add people and groups, see [Access lists](access-lists.md).

## Inheritance

A folder or document that has no list of its own follows the security of the folder above it. The **Security** tab says which applies: **Inherited security** or **Custom security**. See [Security inheritance](inheritance.md).

## Folder rules and cutoff

A folder's rules apply to everyone, whatever their permission. They can refuse:

- **New documents**
- **New folders**
- **Deleting documents**
- **Deleting subfolders**
- **Checking documents out**
- **Checking documents in**

A folder past its cutoff date takes nothing new, whoever asks. In an archive library, documents can't be checked out, whatever the folder's rule says. See [Folder properties](../library/folder-properties.md) and [Cutoff](../records/cutoff.md).

## See what you can do in a folder

Open the folder and click the small info button beside its name (**What you can do in this folder**). The flyout lists every action, grouped:

- **Contents**: **See what is in it**, **Add documents**, **Create folders**.
- **The folder**: **Rename it or change its description**, **Add or change its custom properties**, **Remove its custom properties**, **Move it within the library**, **Move it to another library**, **Delete it**.
- **Management**: **Set its folder rules**, **Change its owner**, **See who has access**, **Change who has access**.

Each action is marked as allowed or not. Point at one you may not do to see the server's reason. An action shut by the folder itself is marked **Cut off** or **Folder rules**. The flyout also lists the folder's rules.

The flyout is about the folder itself. Documents and subfolders can carry rights of their own, so what you can do with each one is checked when you use it.

If you may do everything, it says **You have full control of this folder.** If something is refused, it tells you whom to ask for more access: the library's managers, or your administrator.

<!-- screenshot: folder-rights-flyout | The "What you can do in this folder" flyout open beside a folder's name, with a mix of allowed and refused actions and the folder rules list -->

## When you can't see the access list

If you may not see a folder's access list, its **Security** tab shows a **Your access** card instead: the server's reason, then what you may do in that folder, as in the flyout above.

Guests don't have a **Security** tab.

## See also

- [Access lists](access-lists.md)
- [Security inheritance](inheritance.md)
- [Library members](../library/members.md)
- [Security scenarios](scenarios.md)
