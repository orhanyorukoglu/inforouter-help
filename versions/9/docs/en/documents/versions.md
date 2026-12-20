---
v9_status: reviewed
help_id: documents.versions
---

# Document versions

infoRouter keeps every version of a document. Uploading a document creates its first version, and every check-in adds a new one (see [Checking documents out and in](check-out-and-check-in.md)). You can open, download and publish any earlier version, and delete the ones you no longer need.

Version numbers have three parts: major, minor and revision, for example **2.1.4**. You choose the number when you check in.

## See a document's versions

There are two places:

- **In the list.** Expand the document's row and open the card named for the count, for example **3 versions**.
- **In the viewer pane.** Open the document and look at the **Version history** card on the **Properties** tab.

Each version shows:

| Column | What it means |
|---|---|
| **Version** | The version number. Click it for the version's details. |
| **Status** | **Current**: the published version readers get. **Published**: was published before. **Unpublished**: never published. Shown when the card is opened in full view. |
| **Author** | Who checked in this version. |
| **Publish date** | When it was published, or **—**. |
| **Size** | The file size of this version. |
| **Checksum** | A fingerprint of the file, to check that a copy is identical. When none could be made for a version, the reason is shown in its place. |

## Open a version's details

Click a version number. Its window (for example **Version 2.1.4**) shows its status, author, creation and publish dates, size, checksum, approval status and date, and comment.

From there you can:

- **Download this version**, to get that exact file.
- **Publish this version**, to make it the current version readers get. Not offered for the version that is already current, for e-mail messages, or when you are signed in as a guest.

## Verify a version's checksum

**Verify**, beside a checksum, asks infoRouter whether the stored file still matches the checksum recorded when the version was saved. It is beside every checksum in **Version history**, in a version's details, and beside **Latest version checksum** in the document's properties.

- **Intact**: the stored file is exactly as it was saved.
- **Does not match**: the stored file has changed since it was saved. It may be damaged, or have been changed outside infoRouter; tell your administrator.

If the check cannot be made, the server's reason is shown beside the button, and you can try again.

## Add or edit a version comment

You can add or change the comment on versions you checked in yourself. Click the pencil beside the version (**Add a version comment** or **Edit your version comment**).

## Delete a version

1. Expand the document's row in the list.
2. In its versions card, click the delete button beside the version (**Delete version 2.1.3**).
3. Confirm with **Delete**.

!!! warning "This cannot be undone"
    Deleting a version removes its file and its information from the warehouse permanently.

The latest version cannot be deleted this way.

## Prune old versions

Pruning deletes many old versions in one go, to save space. The server always keeps the current published version, checked-out versions, approved versions, and versions protected by a retention schedule, whatever you choose.

**One document.** In the **Version history** card, click **Prune…**. The **Prune old versions** window offers quick presets:

- **Keep everything**: delete nothing.
- **Delete all unpublished**: remove every unpublished draft and keep all published versions.
- **Keep only the current published version**: the most aggressive.

Or set the number of published and unpublished versions to keep yourself, then click **Prune**.

**Several documents.** Select them in the list and choose **Prune versions** from the **Advanced** menu. Choose **Delete all unpublished**, **Keep only the current published version**, or **Keep a set number**: the most recent N published and M unpublished versions of each document.

**A whole folder.** Choose **Prune folder versions** from the **Advanced** menu. Set **Published versions to keep** (the current version counts as one) and **Unpublished versions to keep**, and turn on **Include subfolders** to go below this folder. Click **Prune versions**, then confirm.

!!! warning "Pruning cannot be undone"
    Pruned versions are deleted permanently. If some documents could not be pruned, infoRouter lists them when it finishes.

E-mail messages are skipped: their content can't be changed.

## See also

- [Checking documents out and in](check-out-and-check-in.md)
- [Publishing rules](publishing.md)
- [Retention schedules](../records/retention.md)
