---
v9_status: reviewed
help_id: get-started.concepts
---

# Basic concepts

A few ideas run through the whole Document Library. This page explains them. In one line: a **library** is a container your administrator gives you access to, a **folder** holds documents, and checking a document out stops anyone else changing it while you work.

<!-- screenshot: concepts-overview | Document Library with the library tree on the left (one library expanded to show folders) and a folder's documents listed on the right -->

## Libraries

A library is the top level of infoRouter. Your administrator decides which libraries you can use: you see only the libraries you are a member of. They are listed in the library tree on the left. Use **Hide the library tree** and **Show the library tree** to make room.

To see which libraries you belong to, open your profile and choose **Library memberships**. Memberships are managed by your administrator; you cannot add yourself to a library.

Some installations have **public libraries**. Guests, who use infoRouter without signing in, see only those, and can only open, read, download and search documents in them.

See [Libraries](../library/libraries.md) and [Library members](../library/members.md).

## Folders

Folders organize the documents in a library. A folder holds documents and other folders, as deep as you need.

Each folder has its own properties: open them to see tabs such as **General**, **Rules**, **Retention**, **Security** and **Subscribers**. Which tabs you see depends on your permissions. Folder rules decide, for example, what may be added to the folder.

See [Folders](../library/folders.md) and [Folder properties](../library/folder-properties.md).

## Documents

A document is a file stored in a folder, in its own format: a Word file stays a Word file, a PDF stays a PDF. Click a document to open it; its properties are on tabs such as **General**, **Security**, **Associations**, **Subscribers**, **Tasks & workflows**, **Logs & reports** and **Retention**.

See [Working with documents](../documents/overview.md) and [Uploading documents](../documents/uploading.md).

## Versions

infoRouter keeps every version of a document. Uploading creates the first version, and every check-in adds a new one, numbered major, minor and revision (for example **2.1.4**).

- **Check out** a document before you change it. While it is checked out to you, nobody else can change it.
- **Check in** to store your changes as a new version.
- Readers get the **Current** version: the one that is published. Earlier versions stay available in the **Version history** card, where you can open, download or publish any of them.

See [Checking documents out and in](../documents/check-out-and-check-in.md) and [Document versions](../documents/versions.md).

## Properties and document types

Beyond its name and description, a document or folder can carry **property sets**: groups of extra fields your administrator defines, such as a project, a customer or an invoice number. Add one with **Add property set**. A document can also have a **Document type**, which classifies it.

Property values can be searched, so filling them in makes documents easier to find.

See [The properties panel](../metadata/properties-panel.md) and [Property sets](../metadata/property-sets.md).

## Security

Every folder and document has an access list: who may do what with it. You see it on the **Security** tab of its properties.

An access list names:

- **All library members**: everyone who belongs to the library.
- Individual users and groups.
- **Anonymous**: guests, in a public library.

Each entry has a permission level. From least to most:

| Level | On a folder | On a document |
|---|---|---|
| **No Access** | The folder cannot be opened at all. | The document cannot be opened. |
| **List** | See what is in the folder. The folder itself is read-only. | |
| **Read** | Read the documents in the folder. | Read the document. |
| **Add** | Add documents to the folder. | |
| **Add & Read** | Read the documents in the folder and add new ones. | |
| **Change** | Also change the folder's properties. | Also change the document's properties and create new versions. |
| **Full Control** | Everything, including changing the folder's security. | Everything, including changing the document's security. |

A new folder or document takes its security from the folder it is in. The **Security** tab says **Inherited security** when the item still uses its parent's list, and **Custom security** when it has a list of its own.

See [Security overview](../security/overview.md), [Access lists](../security/access-lists.md) and [Security inheritance](../security/inheritance.md).

## Searching

The search bar at the top of every screen searches the library. For more precise searches, by property values for example, use advanced search.

See [Searching](../search/overview.md).

## Portals

Portals are the third infoRouter application, for portals and their users. Open it with the **Portals** link in the top bar of the Document Library. The link is shown only if your installation offers Portals.

See [Portals](../portals/overview.md).

## See also

- [Introduction to infoRouter](introduction.md)
- [Signing in](signing-in.md)
- [The Document Library](the-document-library.md)
