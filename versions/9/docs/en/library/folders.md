---
v9_status: reviewed
help_id: library.folders
---

# Creating, renaming, moving and deleting folders

Folders organise the documents in a library. You can create folders inside other folders, rename them, move them somewhere else and delete them. What you may do in a folder depends on your rights there, the folder's rules and whether it is cut off.

## Create a folder

1. Open the folder you want the new folder in.
2. Click **New** in the toolbar and choose **Folder**.
3. In the **New folder** window, type a name in **Folder name**. A name can be up to 128 characters.
4. Click **Create**.

The new folder appears in the list and in the folder tree. If infoRouter refuses the name, the reason is shown in the window. Change the name and click **Create** again.

<!-- screenshot: new-folder | New menu open on a folder with Folder highlighted, and the New folder window with a name typed in -->

You can also start from **Home**: click **Create folder** under **Common actions**, choose the folder in the **Create the folder in** window, click **Continue**, and name the folder as above.

### When you can't add a folder

**Folder** is greyed out when you can't create folders in the open folder. Point at it to see why:

- **The folder is cut off.** Nothing new can be added to a cut-off folder. See [Cutoff](../records/cutoff.md).
- **The folder's rules don't allow new folders.** See [Folder properties](folder-properties.md).
- **You don't have the right** to create folders there.

Next to the folder's name in the path you may see **Documents only** (you can add documents but not folders), **No new content** or **Can't add here**. Point at it for the reason.

## Rename a folder

1. In the folder list, open the folder's row menu (☰) and choose **Rename**, or select the folder and press ++f2++. On a Mac keyboard, press ++fn+f2++.
2. The name turns into a text box. Type the new name.
3. Press ++enter++, or click outside the box, to save. Press ++esc++ to keep the old name.

A name can't be empty, can't be longer than 128 characters, and can't contain any of these characters: `/ \ : * ? " < > | # % & +` or a tab. If infoRouter refuses the new name, the reason is shown under the row and the box stays open so you can try again.

Rename is offered in the list view. You can also change the name in the **Folder name** field of the folder's properties (see [Folder properties](folder-properties.md)).

**Rename** is greyed out when you don't have the right to change the folder's properties; point at it to see why. A cut-off folder can't be renamed.

## Move a folder

Moving a folder moves everything in it: its subfolders and their documents.

1. Select one or more folders in the list.
2. Click **Edit** in the toolbar and choose **Move to…**, or open a folder's row menu (☰) and choose **Move to…**.
3. In the **Move** window, open the folder you want to move it into. To make a new destination folder on the way, click **New folder**.
4. Click **Move here**.

A progress window shows the move. If the destination already has an item with the same name, infoRouter asks what to do in the **Name already exists** window:

- **Skip** leaves the existing item alone and does not move this one.
- **Rename** moves the folder with **(2)**, **(3)** and so on added to its name, until the name is free.
- **Cancel batch** stops the move. Items already moved stay where they are now.

When you move several items, tick **Apply to all remaining conflicts in this batch** to give the same answer for the rest.

Moving and copying work the same way for folders and documents. See [Copying and moving](../documents/copy-and-move.md) for more.

### What you need to move a folder

- **The right to move the folder.** **Move to…** is greyed out when you don't have it; point at it to see why.
- **The right to move it out of its library**, when the destination is in another library. Without it, **Move here** stays greyed out for a destination in another library, and the window says why.
- **Room in the destination.** A moved folder is new in the folder it lands in, so that folder's rules, cutoff and your right to create folders there apply.

A cut-off folder can't be moved.

## Delete a folder

Deleting a folder deletes everything in it as well. The folder and its contents go to the recycle bin.

1. Select one or more folders in the list.
2. Click **Edit** in the toolbar and choose **Delete**, or press ++delete++. You can also open a folder's row menu (☰) and choose **Delete**.
3. Confirm in the window that opens. It says the item will be moved to the recycle bin. Click **Delete**.

To get a deleted folder back, see [Recycle bin](../my-work/recycle-bin.md).

**Delete** is greyed out when you don't have the right to delete, when the folder's rules don't allow it, or when a selected folder is cut off. Point at it to see why.

When you delete several items and infoRouter refuses some of them, the others are still deleted, and the reason for each refusal is shown.

## Keyboard shortcuts

| Action | Keys |
|---|---|
| New folder | ++shift+n++ |
| Rename | ++f2++ |
| Move to… | ++shift+m++ |
| Delete | ++delete++ |

See [Keyboard shortcuts](../get-started/keyboard-shortcuts.md).

## See also

- [Folder properties](folder-properties.md)
- [Copying and moving](../documents/copy-and-move.md)
- [Access lists](../security/access-lists.md)
- [Cutoff](../records/cutoff.md)
- [Recycle bin](../my-work/recycle-bin.md)
