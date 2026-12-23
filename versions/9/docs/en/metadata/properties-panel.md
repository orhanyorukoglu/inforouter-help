---
v9_status: reviewed
help_id: metadata.properties-panel
---

# The properties panel

Every document has properties: its name and description, who owns it, when it was registered and changed, how it is published, and more. You see and edit them in the properties panel, which opens beside the list.

## Open a document's properties

Do one of these:

- Open the document's row menu (☰) and choose **Properties**.
- Select the document and press **Alt+Enter** (**⌥↵** on a Mac).
- While you view a document, click the **View properties** button (the "i" icon) at the top of the pane.

The pane is headed **Document properties**, with the document's name under it.

<!-- screenshot: properties-panel-general | Document properties pane open beside the documents list, General tab, General card expanded -->

## The tabs

| Tab | What it holds |
|---|---|
| **General** | The document's properties, its type, versions, comments, summary, keywords, tags, text and custom properties. |
| **Security** | Who can do what with the document. See [Access lists](../security/access-lists.md). |
| **Associations** | Folders and documents linked to this one. |
| **Subscribers** | Who is notified when the document changes. See [Subscriptions](../notifications/subscriptions.md). |
| **Tasks & workflows** | Tasks assigned on the document and the workflows it has been through. See [Workflows](../workflows/overview.md). |
| **Logs & reports** | The document's logs. See [Logs and reports](../records/logs-and-reports.md). |
| **Retention** | The retention and disposition schedule. See [Retention schedules](../records/retention.md). |

If you are signed in as a guest, you see only **General** and **Associations**, and you cannot change anything.

## The General tab

The **General** tab is a column of cards. Only the **General** card is open when the panel opens; click a card's title to open or close it. Each card has its own refresh button, to read its values from the server again.

### The General card

| Property | What it means |
|---|---|
| **Name** | The document's name. **Show URLs** beside it opens the addresses that reach the document from outside the Document Library. See [Shortcuts and URLs](../documents/shortcuts-and-urls.md). |
| **Path** | The folder the document is in. **Move** beside it moves the document to another folder. See [Copying and moving](../documents/copy-and-move.md). |
| **Description** | A description of the document. |
| **Enhanced by Connect** | Which properties infoRouter Connect filled in, or **—**. See [infoRouter Connect](../integrations/inforouter-connect.md). |
| **Extracted data** | **Awaiting review** while values infoRouter Connect extracted have not been checked, **Reviewed** once they have, otherwise **—**. |
| **Owner** | The document's owner. When the server has them, the owner's e-mail address (a link that starts a message) and mobile number follow. **Disabled** marks an owner whose account is disabled. |
| **Registered by** | Who added the document to infoRouter. |
| **Document ID** | The document's number in infoRouter. |
| **Template ID** | The template the document was made from, or **—**. |
| **Format** | The kind of file, for example a PDF or Word document. |
| **Register date** | When the document was added to infoRouter. |
| **Creation date** | The document's creation date. |
| **Modification date** | When the document last changed. |
| **Checked out by** | Who has the document checked out, or **—**. See [Checking documents out and in](../documents/check-out-and-check-in.md). |
| **Check-out date** | When it was checked out. |
| **Expiration date** | When the document expires. **Edit** beside it changes the date. See [Document expiration](../documents/expiration.md). |
| **Size** | The file size. |
| **Update instructions** | Instructions for whoever updates the document next. |
| **Importance** | **No marking**, **Low**, **Normal**, **High** or **Vital**. |
| **Source**, **Language**, **Author** | Where the document came from, the language it is written in, and who wrote it. The author can be someone other than the person who added it. |

A value that is not set shows **—**.

### Edit the general properties

1. On the **General** card, click **Edit**.
2. Change any of **Name**, **Description**, **Update instructions**, **Importance**, **Source**, **Language** and **Author**. Each text field has a length limit; as you near it, the field shows how close you are.
3. Click **Save**, or **Cancel** to leave the values as they were.

The name cannot be empty.

While the card is in edit mode, **Change…** beside **Owner** gives the document to someone else. See [Changing the owner](../documents/changing-owner.md). The button is greyed out when your installation does not allow ownership to be transferred; point at it to see why.

You edit one card at a time. Save or cancel the card you are editing before you click **Edit** on another. If you move to another document or page with unsaved changes, infoRouter asks whether to save them.

### Other cards

| Card | What it holds |
|---|---|
| **Document type** | The document's type. See [Document types and tags](document-types-and-tags.md). |
| **Thumbnail** | The picture the thumbnail view shows for the document. See [Change a document's thumbnail](#change-a-documents-thumbnail). |
| **Version history** | Every version of the document. See [Document versions](../documents/versions.md). |
| **Comments** | Comments on the document. **Add comment** adds one. See [Comments](../documents/comments.md). |
| **Workflow status** | **Approval status**, **Current workflow**, **Current step number** and **Current step name**. |
| **Publishing rules** | **Latest version number**, **Latest version checksum**, **Published version**, **Publishing rules** and **Version count**. |
| **Completion status** | **Percent complete** and **Completion date**. |
| **Classification settings** | **Classification level**, **Downgrade on** and **Declassify on**. **View classification log** shows the changes made to them. |
| **ISO/Periodic review** | **Last review date** and **Next review date**. See [Periodic review](../records/periodic-review.md). |
| **Summary** | A summary of the document. See [AI summary and document text](../documents/ai-summary-and-text.md). |
| **Keywords** | The document's keywords. |
| **Tags** | The tags applied to the document. See [Document types and tags](document-types-and-tags.md). |
| **Document text** | The document's text. See [AI summary and document text](../documents/ai-summary-and-text.md). |
| **Abstract** | An abstract of the latest version. |
| **Custom properties** | The custom property sets applied to the document. See [Custom property sets](property-sets.md). |
| **Cutoff date** | The document's cutoff date. See [Cutoff](../records/cutoff.md). |
| **View log** | **View log** lists who has opened the document, and which version they read. |

### Change the publishing rule

1. On the **Publishing rules** card, click **Edit**.
2. Choose a **Publishing rule**: **Latest**, **Last approved**, **Tagged version**, **Specific version** or **Unpublished**.
   - For **Tagged version**, enter the **Release tag**. It is required.
   - For **Specific version**, enter the **Internal version #**, for example 1000001 for version 1.0.1.
3. Click **Save**.

See [Publishing](../documents/publishing.md) for what each rule means.

### Change the completion status

1. On the **Completion status** card, click **Edit**.
2. Choose the **Percent complete**, from 0% to 100% in steps of 10.
3. To finish the document, tick **Mark document as complete**. That sets 100% and shows the **Completion date**, filled in with today. Change the date if you need to.
4. Click **Save**.

See [Completion status](../documents/completion-status.md).

### Change the classification

1. On the **Classification settings** card, click **Edit**.
2. Choose the **Classification level**: **No Markings**, **Declassified**, **Confidential**, **Secret** or **Top Secret**.
3. For **Confidential**, **Secret** and **Top Secret**, you can set **Downgrade on** and **Declassify on**. For the other two levels the dates are greyed out.
4. Optionally enter a **Reason** and an **Agency**. They are recorded in the classification log, not on the document, so they start empty every time.
5. Click **Save**.

See [Classification](../records/classification.md).

### Set or remove the cutoff date

On the **Cutoff date** card:

- To set a date, click **Set date…** (or **Change…** when a date is already set), pick the date and click **Apply**.
- To remove it, click **Remove** and confirm with **Remove**. The document becomes editable again.

See [Cutoff](../records/cutoff.md).

### Change a document's thumbnail

The **Thumbnail** card shows the picture the thumbnail view uses for the document. Images get one of their own when they are uploaded; for any other document you can choose a picture.

- **Change thumbnail…** uploads an image you pick. infoRouter makes the thumbnail from it, so any size will do; a file that is not an image is refused, with the reason.
- **Remove** takes the thumbnail away, after asking. The thumbnail view shows the file-type icon instead.

You need the right to change the document's properties. Guests see the thumbnail but cannot change it.

## Associations

The **Associations** tab lists the folders and documents linked to this document. Click **Add association** to link another one. To remove a link, remove it from the list and confirm with **Remove**. Removing an association cannot be undone.

The emails of one conversation are linked to each other by infoRouter as they are saved, as **Email thread**. You do not have to link them yourself.

Each link shows its type as your installation names it. A link that points at this document from another one shows the other side of the relationship. Under a linked document's name, a line gives its file type, **Owner** and, when someone has it, **Checked out by**.

## E-mail messages

You can change an e-mail message's properties like any other document's, but not its content: its **Version history** and **Document text** cards are read-only.

## See also

- [Custom property sets](property-sets.md)
- [Document types and tags](document-types-and-tags.md)
- [Document versions](../documents/versions.md)
- [Access lists](../security/access-lists.md)
