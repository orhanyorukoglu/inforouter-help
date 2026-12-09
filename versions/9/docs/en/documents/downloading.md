---
v9_status: reviewed
help_id: documents.downloading
---

# Downloading documents

You can download a single document as its own file, or several documents and folders together as one zip file. To collect items now and download them later, add them to your download queue.

## Download one document

Do one of the following:

- Open the document's row menu (☰) and choose **Download**.
- Select the document and click **Download** in the selection bar, or choose **Edit** > **Download**.
- While the document is open in the viewer pane, click the download button (the arrow) at the top of the pane.

The file is saved by your browser under the document's name.

Some documents can't be shown in the viewer. Opening one of those downloads it instead. A document that is too large to preview is downloaded too, and infoRouter tells you so.

## Download several items as a zip

1. Select the documents and folders you want. A folder brings everything inside it.
2. Click **Download as zip** in the selection bar, or choose **Edit** > **Download as zip**.

The label changes on its own: with one document selected it reads **Download**, with anything else it reads **Download as zip**.

The server builds one zip file and your browser saves it.

!!! note "Limits on a zip"
    Your administrator can limit how many documents, and how much in total, one zip may hold. When a selection is over the limit, infoRouter shows **Zip download failed.** with the server's reason and, where it can read it, the limit. Select fewer items and try again. If your administrator has switched zip downloads off, the message says so.

If the server leaves some items out of the zip, the zip is still saved. A message then says how many items were left out and lists each one with the server's reason.

<!-- screenshot: documents-download-zip | Library folder with three documents and one folder selected, selection bar showing Download as zip -->

## Your download queue

The download queue is a list you keep of documents and folders to download later. Items stay in it until you remove them.

### Add items to the queue

1. Select one or more documents or folders.
2. Choose **Edit** > **Add to download queue**.

From the clipboard, click **Download queue** to add the items there (see [The clipboard](../library/clipboard.md)).

### Download from the queue

1. Click the **My download queue** button (the arrow) in the top bar. **My Download Queue** opens.
2. Select the items you want.
3. Choose how to download them:
    - **Download as zip** puts all selected documents and folders in one zip file.
    - **Download** saves each selected document as its own file. It works on documents only.

When you click **Download**, the **Download** window lists the documents and saves them one after the other. Each shows **Downloading...**, **Done** or **Failed**, with the server's reason under a failed one. The count at the top shows how many are complete. Click **Cancel** to stop the rest, or **Done** when all have finished.

<!-- screenshot: documents-download-queue | My Download Queue with two documents and a folder, two of them selected, selection bar showing Download as zip and Remove from queue -->

### Remove items from the queue

1. In **My Download Queue**, select the items.
2. Click **Remove from queue**.
3. In the **Remove from download queue** window, click **Remove from queue**.

Only the queue entries are removed. The documents and folders themselves are not deleted.

If the queue is empty, the page shows **Your download queue is empty**.

## Download from other places

The same **Download** action is in **My Documents**, **Checked out**, **Favorites** and **Subscriptions**. With several documents selected there, the **Download** window saves each one as its own file.

From the clipboard, **Download** saves one document as a file and several documents as one zip. Folders in the clipboard are skipped, and infoRouter tells you how many.

## On a phone

A phone downloads one document at a time. **Download as zip** and **Add to download queue** are not offered.

## Keyboard shortcuts

| Action | Keys |
|---|---|
| Download | ++shift+d++ |
| Add to download queue | ++shift+q++ |

These work while the shortcut letters are switched on (see [Keyboard shortcuts](../get-started/keyboard-shortcuts.md)).

## See also

- [Viewing documents](viewing.md)
- [The clipboard](../library/clipboard.md)
- [Document versions](versions.md)
- [Using infoRouter on a phone](../get-started/using-a-phone.md)
