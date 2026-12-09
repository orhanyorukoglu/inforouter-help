---
v9_status: reviewed
help_id: library.review-view
---

# Review view

The review view shows one document at a time, with a drawer beside it where you decide what should happen to it. It is made for working through a folder of incoming documents: read each one, give it a document type and properties, start a workflow, set a retention schedule, or file it into another folder, then step to the next.

Moving is optional. Many documents only need a type or their properties filled in where they already are.

The review view is available in a library folder or over search results. It is not offered when you are signed in as a guest.

<!-- screenshot: review-view-overview | Review view with a PDF on the left, the Review tab of the drawer on the right showing Target folder, Workflow, Document type and Document properties cards -->

## Open the review view

There are three ways in:

- **The whole folder or search results.** In the footer of the document list, click the **Review view** button (the eye, beside **List view** and **Thumbnail view**). With nothing checked, the review view walks every document in the folder, or in the search results.
- **Some documents.** Check the documents in the list first, then click **Review view**. Only the checked documents are walked. Checked folders are ignored.
- **One document.** Open the row menu (☰) and choose **Review**, or press **Alt+Y** (**⌥Y** on a Mac).

A document whose status shows **Needs review** has values filled in by infoRouter Connect that are waiting to be checked. Click **Needs review** to open that document in the review view with the **Document properties** tab open on its custom properties, so you can check the values against the document.

The review view takes the whole workspace: the library tree, the list and the viewer pane are hidden while it is open.

## Read the document

The left side shows the document, opened at 75% so it fits beside the drawer. You can still zoom. The header shows the file name, its size, and the infoRouter Connect mark if Connect has worked on it.

### Step through the documents

When you are reviewing more than one document, the arrows in the header move to the **Previous document** and **Next document**. You can also use the left and right arrow keys, except while you are typing in a field.

The counter, for example **3 / 50**, counts the documents on the page of the list that is loaded. The arrows carry on into the next page, so you can walk the whole folder.

### Enhance with infoRouter Connect

If infoRouter Connect has not worked on the document yet, the header offers **Enhance with infoRouter Connect**. When Connect cannot be used, the button is greyed out and its tooltip says why, for example **infoRouter Connect cannot read this kind of file.** While Connect is working, the button shows **Enhancing…**. See [infoRouter Connect](../integrations/inforouter-connect.md).

## Decide what happens to the document

The **Review** tab of the drawer has one card for each thing you can change. Every card opens on what the document already has, so you see its current state and change only what needs changing. Only what you change is saved.

### Target folder

**Current folder** shows where the document is now. To move it, click **Choose…**, pick a folder in the **Move into** window and click **Use this folder**. The card then shows **Moving to**. Click **Change** to pick another folder, or **Clear** to leave the document where it is.

The folder you choose stays chosen as you step to the next document, so you can file a run of similar documents to the same place.

A moved document counts as a new document in the target folder, so that folder's rules for new documents and your rights there apply. A document that is cut off cannot be moved. See [Copying and moving](../documents/copy-and-move.md) and [Cutoff](../records/cutoff.md).

### Workflow

Choose a workflow in **Send to workflow (optional)** to start it on the document. The list offers the workflows that run in the target folder, or in the document's own folder if it is not moving. Workflows that are not active are shown as **(not active)** and cannot be chosen. If the workflow asks who its first step goes to, choose the people below the list.

The workflow also stays chosen as you step through the documents. Choosing another target folder clears it. See [Sending a document to a workflow](../workflows/sending-to-workflow.md).

### Document type

Choose the type in **Document type**, or **Generic document** for none. A document type can require a property set of its own; it then appears in the **Document properties** card. See [Document types](../admin/document-types.md).

### Document properties

This card shows every property set the document already has, each in its own box, the same as in the properties panel. Each box has its own buttons, which save at once, without **Apply changes**:

- **Approve**, on a set filled in by infoRouter Connect that shows **Awaiting review**: the values are right. The set is saved as it is and marked **Reviewed**.
- **Edit**: change the values, then click **Save property set**. Saving is also the review.
- **Delete**: remove the set's values from the document.

A document that was moved earlier in this review shows its sets without the buttons.

When the folder asks every document for a property set, or the chosen document type requires one, and the document does not have it yet, its fields appear below the boxes. Fill them in. Fields marked **Required** must be filled in before you can apply; **Apply changes** adds the set. See [Property sets](../metadata/property-sets.md#values-filled-in-by-inforouter-connect).

### Retention and disposition

Choose a schedule in **Retention schedule**, or **No schedule** to remove it. When the document's schedule has worked out its dates, the card shows **Retain until** and **Disposition date**. See [Retention schedules](../records/retention.md).

If your installation is not licensed for workflows, the **Workflow** card says so instead of offering a list. Without the retention licence, the **Retention and disposition** card shows the document's current **Schedule** but does not let you change it.

## Apply the changes

Click **Apply changes** at the foot of the drawer. When a target folder is chosen, the button reads **File document →** followed by the folder.

If the button is greyed out, the line above it says why, for example that a required field is empty, or **Nothing to apply yet — change something, choose a folder, or pick a workflow.**

infoRouter saves the property values first, then the document type, then the retention schedule, then moves the document, and starts the workflow last. When it is done, the review view moves to the next document.

If a step is refused, the review view stays on the document and shows the server's reason above the button, with what was already applied. If only the workflow fails, everything else stands and a message says so.

A document you have filed or saved shows **Filed to** its folder, or **Saved**, in the header. You can step back to it, but a document that has been moved cannot be filed again from here.

## See all of a document's properties

The **Document properties** tab of the drawer shows the same properties panel as the viewer pane, for the document on screen. It stays open as you step through the documents. Click **Review** to go back. See [The properties panel](../metadata/properties-panel.md).

You can drag the drawer's left edge to make it wider or narrower.

## Leave the review view

Click **Exit review**, or press **Esc**. If you have changed something in the drawer and not applied it, Esc asks first: **Discard** to leave, or **Keep editing** to stay. **Exit review** leaves at once.

The list is refreshed when you leave, so documents you moved are no longer in it.

## See also

- [Views and columns](views-and-columns.md)
- [infoRouter Connect](../integrations/inforouter-connect.md)
- [Copying and moving](../documents/copy-and-move.md)
