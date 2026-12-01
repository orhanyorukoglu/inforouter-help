---
v9_status: reviewed
help_id: documents.ai-summary-and-text
---

# Summary, abstract and document text

Besides its file, a document can carry three pieces of text:

- **Summary**: a short summary of the document. infoRouter Connect can write it, or you can write it yourself.
- **Abstract**: a stored abstract of the document. You can read it but not change it.
- **Document text**: the plain text of the document, kept separately from the file. You can add, edit and clear it.

!!! note "infoRouter Connect is licensed separately"
    infoRouter Connect is the AI service that generates summaries and other content. It is a separate licence. When your installation does not have it, **Enhance with infoRouter Connect** is shown in the menu but cannot be used, and says why. You can still read stored text and write a summary or document text yourself.

## Where to find them

**In the document's properties.** Open the document's properties (**Document properties**). The **Summary**, **Document text** and **Abstract** cards are there. Like most cards, they start closed: click a card's title to open it.

**In the list.** Expand the document's row. Under the description, a line of buttons opens the extra cards:

- **Summary**, or **Add summary** when the document has none yet. **Add summary** is not offered to guests.
- **Abstract**, only when the document has one.

**Show all** opens every card at once.

## Text written by infoRouter Connect

A card whose content infoRouter Connect produced shows a sparkle beside its title, labelled **Assisted by infoRouter Connect**. The **Enhanced by Connect** field in the document's properties lists what Connect wrote.

Under a summary or abstract, a line such as **Applied by infoRouter Connect · Sep 25, 2026, 01:44 AM** says who set the text and when. If a person wrote it, their name is shown instead.

Under a summary, the line also says which version it was made from, for example **Summary of version 2.1.4**. When the document has a newer version, it adds **A newer version exists** with that version's number.

## Generate a summary with infoRouter Connect

1. In the list, open the document's row menu.
2. Choose **Enhance with infoRouter Connect**.
3. In the **infoRouter Connect** window, choose what Connect should produce and start it. See [infoRouter Connect](../integrations/inforouter-connect.md).

The work runs in the background. A message says **Enhancing in the background**, and you are notified when it is ready. You can keep working meanwhile.

While Connect works on a document:

- Its row in the list is tinted and its **Status** column shows **Enhancing**.
- Its **Summary** card says **Being generated in the background — you'll be notified when it's ready.**
- The **Activity** button in the top bar lists it as **Enhancing…**. When the work ends, the entry changes to **Enhanced**, **Failed**, **Nothing to enhance** or **Still processing**.

**Enhance with infoRouter Connect** is not offered for file types Connect cannot read, or when you are signed in as a guest.

<!-- screenshot: ai-summary-enhancing | Documents list with one row tinted and showing the Enhancing status, the Activity list open beside it -->

## Read, write and edit the summary

Open the **Summary** card. What it shows depends on the document:

| The card shows | What it means |
|---|---|
| The summary text | A summary is stored. Click **Edit** to change it. |
| **No summary stored.** | There is none yet. Generate one with **Enhance with infoRouter Connect**, or click **Write one manually**. |
| **No summary available for this document.** | No summary can be shown for it. You can still click **Write one manually**. |
| An error in red | Generating the summary failed. The reason is shown. You can still click **Write one manually**. |

To write or edit a summary:

1. Click **Write one manually** or **Edit**.
2. Type the summary. As you near the maximum length, a counter appears under the box.
3. Click **Save**, or **Cancel** to leave it unchanged.

A summary cannot be emptied: **Save** stays unavailable while the box is blank. To replace a summary, type the new text, or generate a new one with **Enhance with infoRouter Connect**.

If you move to another document or close the viewer with unsaved changes, infoRouter asks **Discard your changes to the summary?** first.

## Read the abstract

Open the **Abstract** card. It shows the stored abstract, or **No abstract stored for this document.** Click the refresh button in the card's header to read it again.

The abstract cannot be edited in the Document Library.

## Add, edit and clear the document text

The document text is plain text stored with the document, apart from its file. Changing it does not change the file.

Open the **Document text** card. It shows the text and its length in characters, or **No text content**. You can also open the card in full view, which gives the text the whole window.

**To add or edit the text:**

1. Click **Add text** (when there is none) or **Edit**.
2. Type or change the text.
3. Click **Save**. Click **Cancel**, or press Esc, to stop without saving.

If you move to another document or close the viewer with unsaved changes, infoRouter asks **Discard your changes to the document text?** first.

**To clear the text:**

1. Click **Clear** on the card.
2. In **Clear document text**, confirm with **Clear**. Only the stored text is removed; the file is not affected.

The document text is read from the latest published version. A document with no published version may show an error instead of its text. You can still add text to it.

## E-mail messages and guests

The document text of an e-mail message can be read but not changed: there is no **Add text**, **Edit** or **Clear**. Its summary can be written and edited like any other.

Guests can read all three cards and change none of them.

## See also

- [infoRouter Connect](../integrations/inforouter-connect.md)
- [Document versions](versions.md)
- [Document types, tags and keywords](../metadata/document-types-and-tags.md)
