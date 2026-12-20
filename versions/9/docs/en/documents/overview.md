---
v9_status: reviewed
help_id: documents.overview
---

# Working with documents

Everything you can do with a single document starts from its row in the list: click its name to open it, or open its action menu to work on it.

## Open a document's action menu

Every row in the list has a **☰** button at the right end of its name. Click it to see what you can do with that document or folder.

<!-- screenshot: documents-row-menu | A library folder listing with the ☰ action menu open on a Word document row, showing Properties, Download, Rename, Copy to…, Move to…, Delete, Check out, Edit, Add comment, Add to, Send to, Create task… -->

The menu only lists what makes sense for that row. For example, **Check in** appears only on a document you have checked out, and **Security** only on a folder.

Where an item has a keyboard shortcut, the shortcut is printed beside it. The shortcut acts on the row you are on. See [Keyboard shortcuts](../get-started/keyboard-shortcuts.md).

## What the menu offers

| Item | What it does | Shown for |
|---|---|---|
| **Properties** | Opens the item's properties. See [The properties panel](../metadata/properties-panel.md). | Documents and folders |
| **Download** | Downloads the document. See [Downloading documents](downloading.md). | Documents |
| **Edit URL** | Changes the address a URL document points to. See [Shortcuts and URLs](shortcuts-and-urls.md). | URL documents |
| **Security** | Opens the folder's access list. See [Access lists](../security/access-lists.md). | Folders |
| **Rename** | Renames the item in place, on its row. | Documents and folders, in the list view |
| **Copy to…** | Copies the item to another folder. See [Copying and moving](copy-and-move.md). | Documents and folders |
| **Move to…** | Moves the item to another folder. | Documents and folders |
| **Delete** | Deletes the item. See [Deleting documents](deleting.md). | Documents and folders |
| **Check out** | Locks the document so you can work on a new version. See [Checking documents out and in](check-out-and-check-in.md). | Documents nobody has checked out |
| **Check in** | Uploads your new version and releases the lock. | Documents you have checked out |
| **Undo checkout** | Releases your lock without adding a version. With full control of a document you also see **Undo checkout (held by** *name***)** on someone else's check-out. | Documents you have checked out |
| **Edit** | Opens the document for editing. For HTML, text, Markdown, JSON, XML, YAML and log files this is the editor in your browser. For Word, Excel and PowerPoint files it opens the file in that application on your computer, and the hover text names it (for example **Opens in Word on this computer**). See [Editing documents](editing.md) and [Editing in Office](../integrations/editing-in-office.md). | Documents that are not checked out by someone else |
| **Add comment** | Adds a comment to the document. See [Comments](comments.md). | Documents |
| **Add to** › **Clipboard** | Puts the item on your clipboard. See [The clipboard](../library/clipboard.md). | Documents and folders |
| **Add to** › **Favorites** | Adds the item to your favorites. See [Favorites](../my-work/favorites.md). | Documents and folders |
| **Send to** › **Email…** | Sends a link to the document by e-mail, with your subject and message. See [Send documents by e-mail](#send-documents-by-e-mail). | Documents |
| **Send to** › **Workflow…** | Starts a workflow on the document. See [Sending a document to a workflow](../workflows/sending-to-workflow.md). | Documents |
| **Create task…** | Creates a task for the document. See [Creating tasks](../tasks/creating.md). | Documents |
| **Go to folder** | Opens the folder the document is in. On a shortcut, opens the folder of the document it points to. | Documents in search results and tasks, and document shortcuts |
| **Enhance with infoRouter Connect** | Sends the document to infoRouter Connect. See [infoRouter Connect](../integrations/inforouter-connect.md). | Documents Connect can read |
| **Review** | Opens this document in the review view. See [The review view](../library/review-view.md). | Documents, in a library folder listing |

**Edit** for Word, Excel and PowerPoint files is offered only when your administrator has left desktop editing switched on.

## Send documents by e-mail

**Send to** › **Email…** mails links to one or more documents. Select several documents first to send them in one message.

1. In **To**, add who gets it:
    - **Add people** picks people from infoRouter. People without an e-mail address are greyed out.
    - **Add group** picks a group. Each member gets the message; members whose account is disabled, or who have no e-mail address, are left out.
    - Type any e-mail address and press **Enter** to add someone outside infoRouter.
2. Change the **Subject** if you like. It starts as the document's name, or the number of documents.
3. Write a **Message** (optional). Left empty, the e-mail says the documents have been shared with them.
4. Click **Send**.

The e-mail carries links to the documents, not the files. Recipients sign in to open them, and see only what they are allowed to. If the server refuses the message, for example because sending e-mail is switched off, its reason is shown in the window and nothing is sent.

## Items that are greyed out

An item that is shown but greyed out cannot be used right now. Point at it to see why. This happens when:

- **The folder does not allow it.** For a folder row, infoRouter asks the server for your rights when you open the menu, and greys out what you may not do.
- **A licensed module is not available.** **Workflow…** and **Create task…** need the workflow module; **Enhance with infoRouter Connect** needs infoRouter Connect. If your installation is not licensed for the module, the item says so.

## Documents that offer less

Some documents leave items out of the menu altogether:

- **E-mail messages** (.eml, .msg): their content can't be changed, so there is no **Check out**, **Check in**, **Edit** or **Edit URL**. **Undo checkout** stays, to release an old lock. See [E-mail and attachments](e-mail-and-attachments.md).
- **Cut-off documents**: no **Rename**, **Move to…**, **Delete**, **Check out**, **Check in**, **Edit** or **Edit URL**. A cut-off folder cannot be renamed, moved or deleted. See [Cut-off](../records/cutoff.md).
- **Documents in an archive library** cannot be checked out. See [Archive libraries](../records/archive-libraries.md).
- **Documents checked out by someone else**: no **Edit** or **Check in** for you, and no **Undo checkout** unless you have full control of it (see [Release someone else's check-out](check-out-and-check-in.md#release-someone-elses-check-out)).

## Signed in as a guest

A guest can read but not change anything. The menu shows a guest only **Properties**, **Download** and **Go to folder**. Everything else is left out, not greyed out.

## On a phone

On a phone the menu leaves out **Security**, **Enhance with infoRouter Connect**, **Review**, **Check out**, **Check in** and **Add to** › **Clipboard**. **Undo checkout** stays, so you can release a lock you left behind. Keyboard shortcuts are not shown. See [Using a phone](../get-started/using-a-phone.md).

## Kinds of documents

Most documents are files you upload, such as Word, Excel, PowerPoint and PDF files. A few kinds behave differently:

- **URL documents** point to a web page. See [Shortcuts and URLs](shortcuts-and-urls.md).
- **Document shortcuts** point to a document in another folder. On a shortcut, **Go to folder** opens the folder of the document it points to. See [Shortcuts and URLs](shortcuts-and-urls.md).
- **E-mail messages** are kept as a record: their content is locked. See [E-mail and attachments](e-mail-and-attachments.md).
- **HTML, Markdown and text documents** can be edited in the browser. See [Creating documents](creating.md) and [Editing documents](editing.md).

## See also

- [Uploading documents](uploading.md)
- [Viewing documents](viewing.md)
- [Document versions](versions.md)
