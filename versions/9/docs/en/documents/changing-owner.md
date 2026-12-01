---
v9_status: reviewed
help_id: documents.changing-owner
---

# Changing the owner

Every document and folder has an owner. You can hand one or more documents and folders over to another user, for example when someone changes role or leaves.

You can change the owner of one item from its properties, or of several at once from the list.

!!! note
    If ownership transfer is turned off for your installation, **Change owner** and **Change…** are greyed out. Hover over them to see why. An administrator turns it on in the Control Panel's General settings.

## Change the owner of one document

1. Open the document's properties.
2. On the **General** tab, click **Edit** on the general properties card.
3. Beside **Owner**, click **Change…**.
4. Choose the new owner (see [Choose the new owner](#choose-the-new-owner)).
5. Click **Change owner**.

The owner changes as soon as you click **Change owner**. It does not wait for **Save** on the card.

If your administrator has infoRouter ask for your password again before this action, the **Confirm your password** window opens first. See [When infoRouter asks for your password again](../get-started/signing-in.md#when-inforouter-asks-for-your-password-again).

## Change the owner of one folder

1. Open the folder's properties.
2. On the **General** card, click **Edit**.
3. Beside **Owner**, click **Change…**. If you are not allowed to change this folder's owner, the button is greyed out; hover over it to see why.
4. Choose the new owner (see [Choose the new owner](#choose-the-new-owner)).
5. To hand over everything inside the folder as well, turn on **Apply to subfolders**.
6. Click **Change owner**.

As with documents, the change is made at once, not when you save the card.

## Change the owner of several items

1. In the list, select the documents and folders.
2. Open the **Tools** menu and choose **Change owner**.
3. Choose the new owner (see [Choose the new owner](#choose-the-new-owner)).
4. If the selection includes folders, you can turn on **Apply to subfolders** to hand over everything beneath them too.
5. Click **Change owner**.

The button counts the items as it goes, for example **Changing… 3/10**.

**Change owner** is not offered on a phone or to guests, and it is greyed out when nothing is selected or when you are not allowed to change the owner of the selection. You can also open it with a keyboard shortcut (see [Keyboard shortcuts](../get-started/keyboard-shortcuts.md)).

<!-- screenshot: change-owner-dialog | The Change owner window for one folder: Current owner filled in, a new owner picked, Apply to subfolders visible -->

## Choose the new owner

The **Change owner** window shows:

- **Current owner**, when you are changing one item. For several items it says how many documents and folders will be handed over instead.
- **New owner**: **No one selected yet** until you choose someone.

Click **Select…** to open the **Choose the new owner** window. It lists your coworkers; type in the filter box to narrow the list. Click a person, then click **Make owner**. To pick someone else, click **Change…** beside the name.

**Apply to subfolders** appears only when a folder is among the items. It is off every time the window opens.

## When something does not change

- If every item is changed, infoRouter confirms it, for example "Owner changed to Anna Smith."
- If only some items are changed, infoRouter says how many and lists the ones that were not, with the reason the server gave.
- If a folder was changed but some items beneath it kept their owner, those items are listed.
- If nothing could be changed, the window stays open with the reason and your choice intact, so you can try again.

## See also

- [Properties panel](../metadata/properties-panel.md)
- [Folder properties](../library/folder-properties.md)
