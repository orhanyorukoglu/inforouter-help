---
v9_status: reviewed
help_id: documents.deleting
---

# Deleting documents

Deleting a document moves it to the recycle bin. It is not removed for good: you can restore it from there (see [My recycle bin](../my-work/recycle-bin.md)).

## Delete one document

1. In the list, open the document's row menu (☰).
2. Choose **Delete**.
3. The **Delete document** window asks: Are you sure you want to delete the document? It will be moved to the recycle bin. Click **Delete**.

infoRouter confirms with **Item deleted.**

If your administrator has infoRouter ask for your password again before this action, the **Confirm your password** window opens first. See [When infoRouter asks for your password again](../get-started/signing-in.md#when-inforouter-asks-for-your-password-again).

## Delete several documents at once

1. Select the documents with their checkboxes. You can select folders in the same go.
2. Do one of the following:
    - Click **Delete** in the bar above the list that shows how many items are selected.
    - Choose **Edit**, then **Delete**.
    - Press the **Delete** key.
3. The **Delete** window lists the items you selected and says they will be moved to the recycle bin. Click **Delete**.

<!-- screenshot: documents-deleting-confirm | The Delete confirmation for three selected documents, listing their names, with Cancel and Delete buttons -->

The confirmation starts on **Cancel**, so pressing Enter by mistake deletes nothing.

If a document you are viewing is deleted, the viewer closes.

## When something cannot be deleted

**Delete** is greyed out, and pointing at it tells you why, when:

- A selected document is cut off. For example: **This document is cut off, so it cannot be deleted.** See [Cut-off](../records/cutoff.md).
- The folder's rules do not allow deleting documents here: **Not permitted in this folder**.
- You do not have the right to delete in this folder. The reason names the library's managers you can ask.

The server makes the final check. From the row menu, a refusal is shown in the server's words. For a selection, a window titled **Delete failed** (or, for example, **Delete failed for 2 of 5 items**) lists each item that stayed, with the server's reason. The items that were deleted are gone from the list; the ones that failed stay selected so you can see them. When the refusal comes from a folder rule, the reason adds which folder's **Document Deletes** setting to change.

## Deleting folders

Folders are deleted the same way, and with everything in them. See [Folders](../library/folders.md).

## See also

- [My recycle bin](../my-work/recycle-bin.md): restore deleted documents
- [Document versions](versions.md): delete single versions of a document
- [Retention schedules](../records/retention.md)
