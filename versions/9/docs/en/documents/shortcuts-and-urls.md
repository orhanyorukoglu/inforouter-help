---
v9_status: reviewed
help_id: documents.shortcuts-and-urls
---

# Shortcuts, URL documents and document URLs

This page covers three ways of pointing at something without copying it:

- A **shortcut** is a document that points to another document in infoRouter. Its name ends in **.lnk**.
- A **URL document** is a document that holds a web address. Its name ends in **.url**.
- **Document URLs** are the web addresses of a document, to paste into an e-mail or a ticket.

## Create a shortcut

A shortcut lets a document appear in a second folder without a second copy.

1. Open the folder where the shortcut should go.
2. Choose **New**, then **Shortcut** (or press Shift+K).
3. In **Choose the shortcut's document**, find the document the shortcut should point to and click **Make shortcut**. Only documents can be picked, not folders.
4. In **Create shortcut**, check the **Name**. It starts as the target document's name. infoRouter adds **.lnk** to the end.
5. Click **Create**.

The shortcut appears in the folder.

<!-- screenshot: create-shortcut | Create shortcut window with the target document in the header and the Name field ending in .lnk -->

## Work with a shortcut

- **Find the original.** Open the shortcut's menu (☰) and choose **Go to folder**. infoRouter opens the folder that holds the target document.
- **See the target's properties.** Open the shortcut in the viewer pane. Its **General** card shows the shortcut's own details, and **Target document name** links to the target: click **Show the target document's properties** to open them.

## Create a URL document

A URL document keeps a web address in a folder, next to the documents it belongs with.

1. Open the folder where the URL document should go.
2. Choose **New**, then **URL** (or press Shift+L).
3. Enter a **Name**. Dots are not allowed. infoRouter adds **.url** to the end.
4. Enter the **URL**, for example `https://example.com`.
5. Click **Create**.

Both fields are required.

<!-- screenshot: create-url | Create URL window with Name and URL filled in -->

## Change a URL document's address

1. Open the URL document's menu (☰) and choose **Edit URL**.
2. Change the **URL**. The name cannot be changed here.
3. Click **Save**.

**Edit URL** is not offered to guests or for a cut-off document (see [Cutoff](../records/cutoff.md)).

## When New is unavailable

**URL** and **Shortcut** are greyed out when you cannot add documents to the open folder, for example because you lack the right or the folder's rules do not allow new documents. The menu says why. Neither is offered on a phone.

## Copy a document's URLs

Every document has web addresses you can send to someone.

1. Open the document in the viewer pane, on its **Properties** tab.
2. In the **General** card, click **Show URLs** beside the name.
3. The **Document URLs** window lists four addresses. Click the copy button beside one, or click the address to open it.

| Address | What it is for |
|---|---|
| **Path URL** | Readable, but breaks if the document is renamed or moved. |
| **ID URL** | Survives renames and moves: it addresses the document itself. |
| **Search URL** | Another address by the document's ID. |
| **WebDAV URL** | Opens in a desktop app that edits over WebDAV, such as Microsoft Office. |

Every link downloads the document. Anyone who follows one without an infoRouter session is asked to sign in first, then the download starts.

<!-- screenshot: document-urls | Document URLs window showing the four addresses with their copy buttons -->

## See also

- [Creating documents](creating.md)
- [Copying and moving documents](copy-and-move.md)
- [Downloading documents](downloading.md)
- [The properties panel](../metadata/properties-panel.md)
