---
v9_status: reviewed
help_id: security.inheritance
---

# Security inheritance

Every folder and document in infoRouter has an access list: who may do what with it (see [Access lists](access-lists.md)). Most items don't need a list of their own. They follow the security of the folder they are in. This is called inheritance.

## Inherited and custom security

Open a folder or a document and go to its **Security** tab. Above the list, a label tells you where the item's security comes from:

- **Inherited security**: the item follows the access list of the folder above it.
- **Custom security**: the item has an access list of its own, or sits under a folder that does.

Beside the label you can see who applied the current list and when, for example **Applied by** a user **on** a date.

## New documents inherit their folder's security

When you upload a document, click **Next** in the **Document metadata** window to reach **Document security**. It shows **Inherited from destination folder**, with that folder's path and its access list. You can't change it there: the document doesn't exist yet. Once the document is created, you can give it its own list on its **Security** tab.

## See which items below a folder have their own security

Only items with a list of their own differ from the folder above. To find them:

1. Open the folder and go to its **Security** tab.
2. Click **View security below**.

The **Security below this folder** window opens. You need the right to change the folder's security to see it. If you don't have it, the window shows the server's reason instead.

<!-- screenshot: security-below | The Security below this folder window for a folder with a few subfolders and documents that have their own list, one row opened to show its access list -->

At the top, a summary says how much of what is under the folder follows its security, for example **3 of 4 subfolders and 12 of 40 documents** under it follow its security, and how many do not. If nothing below has a list of its own, it says that everything under the folder follows its security.

Below the summary is a row for every subfolder and document with an access list of its own. Items that only inherit are not listed; they are counted on the item they inherit from. Rows are indented by how many lists lie between them and the folder. Each row shows:

- The item's name and path.
- For a folder, how much under it follows its list (for example **2 of 3 subfolders under it follow this list**), or **Nothing under it**.

Click a row to open it and see its access list. Click **Open folder** to go to that folder in the library, or **Open its folder** to go to the folder a document is in.

You can change what the window shows:

| Control | What it does |
|---|---|
| **Show** | How many levels of lists to show: **Nearest only**, **Two levels**, **Three levels** or **Every level**. |
| **Include documents** | Turn off to list only folders. |

If there are too many items to list, the list stops part way and the window says so. The counts in the summary still cover everything. Show fewer levels, or turn off **Include documents**, to see the rest.

## Apply a folder's security to everything below it

When you change a folder's access list, items below it that inherit take the new list. Items with security of their own keep theirs, unless you apply the list to the whole folder:

1. Open the folder's **Security** tab and click **Edit security**.
2. Change the list if you need to.
3. Turn on **Apply to subfolders and documents**.
4. Read the note that appears, then click **Save changes**.

The note tells you what saving will reach before you save:

- If items under the folder have security of their own, it says how many, and that saving replaces it with this list. Click **See which** to open the **Security below this folder** window and see them.
- If everything under the folder already follows its security, it says so: those items take the new list either way.
- If nothing is under the folder yet, only the folder itself changes.

!!! warning "Replaced lists are not kept"
    Saving with **Apply to subfolders and documents** turned on replaces the access list of every subfolder and document under the folder, including the ones that had their own. Check **See which** first.

Afterwards, everything under the folder follows its security again.

If your administrator has infoRouter ask for your password again before this action, the **Confirm your password** window opens first. See [When infoRouter asks for your password again](../get-started/signing-in.md#when-inforouter-asks-for-your-password-again).

## See also

- [Access lists](access-lists.md)
- [Security overview](overview.md)
- [Security scenarios](scenarios.md)
- [Uploading documents](../documents/uploading.md)
