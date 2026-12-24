---
v9_status: reviewed
help_id: integrations.inforouter-connect
---

# infoRouter Connect

infoRouter Connect reads your documents with AI. It can write a summary, a description or an abstract, pick keywords, recognize text on scanned pages, match a document type, and fill in a property set's fields from what the document says.

infoRouter Connect is licensed separately and has its own documentation. This page only shows where it appears in the Document Library. Where your installation is not licensed for it, the Document Library says so instead of offering it.

## Enhance documents

1. Open a document's row menu (☰) and choose **Enhance with infoRouter Connect**. Or select several documents and click **infoRouter Connect** in the selection bar.
2. In the **infoRouter Connect** window, choose what to produce under **Generate**: **Summary**, **Description**, **Abstract**, **Keywords**, **Document type**, **OCR text**, **Markdown** or **Redacted text**. **All** and **None** select or clear them all.
3. To fill in a property set, choose it under **Extract data**, in **Property set**.
4. Under **Settings**, choose the **Version** to read (for several documents, each is read at its latest published version), whether to **Scrub personal data**, the **Maximum keywords**, and whether to **Force refresh** answers that are already stored.
5. Click **Submit**.

The work runs in the background, and you are told when it is ready. For an image, **OCR text** is the only choice. A TIFF scan offers every choice, unless your server is set up without TIFF among the file types infoRouter Connect can read. File types infoRouter Connect cannot read are left out of the request.

infoRouter Connect accepts files of up to 50 MB, unless your administrator set another limit. An email counts with its attachments, which take up about a third more room when they are sent. A larger file is not processed.

Where infoRouter Connect is available for emails, the window offers only **Summary**, **Description** and **Abstract** for an email, written from the email and its attachments together. infoRouter fills in an email's properties when it arrives. If you select emails together with other documents, every choice stays available, and the emails get only these three.

When **Markdown** or **Redacted text** is ready, it opens in its own **infoRouter Connect** window, where you can copy it.

## Compare a document's text with its redacted text

infoRouter Connect can show a document's text beside the same text with personal data replaced by **[REDACTED]**.

1. Open the document's row menu (☰) and choose **Compare text and redacted text**.
2. Wait while infoRouter Connect reads the document. Most files take a few seconds; a long scan can take minutes. You can close the window meanwhile: the work goes on, and opening it again shows the result.
3. Use **Side by side**, **Document text** and **Redacted text** to choose what to see. **Copy** copies the text it stands beside.

The newest version is read, whether or not it is published. Where a document already has document text, that text is used.

To have the file itself read from the start, click **Read again** and confirm. Both texts are replaced, including any correction made by hand to the document text. This can be done once for each version; after that the button is greyed out. A new version is read afresh.

To keep one of the texts as a document of its own:

1. Click **Save as new document**.
2. Under **Text to save**, choose **Redacted text** or **Document text**.
3. Change the **Name of the new document** if you want to, and click **Save document**.

The new document is a plain text file (.txt) in the same folder. The original is not changed.

!!! warning "Read the redacted text before you share it"
    Redaction is automatic and may miss something.

**Compare text and redacted text** is not offered for emails, for file types infoRouter Connect cannot read, on a phone, or when you are signed in as a guest. **No text in this document** means infoRouter Connect found nothing to show, which happens with pictures.

## Set up a folder

A folder can have infoRouter Connect process every document uploaded, checked in, imported, copied or moved into it. Documents already in the folder are not processed: enhance those from their own menu.

1. Open the folder's properties and go to the **Connect** tab (see [Folder properties](../library/folder-properties.md)).
2. Click **Set up infoRouter Connect**, or **Change settings** if it is already set up.
3. Choose the operations, the property set to extract into, whether to **Scrub personal data**, and whether to **Apply to subfolders**.
4. Click **Save**.

For **Scrub personal data**, **Server default** follows your server's own setting and shows whether that is on or off. **Yes** always masks personal data before the text reaches the AI provider. **No** never does: documents are then sent as they are, and PDFs and scans as the original file. A choice of **Yes** or **No** applies whatever the server's setting is.

Only an administrator or a manager of the library can change these settings. Other signed-in users can see them but not change them.

A folder that is set up shows **infoRouter Connect ON** at the right of its path. Point at it to see what it does, and click it to open the folder's **Connect** tab. When the list is narrow, for example with a document open beside it, it shows only the Connect icon, and the folder names in the path are shortened with **…**. Point at a name to see it in full.

## See every folder that uses Connect

Administrators and library managers can list every folder in which Connect runs, and so what it costs:

1. In a library, choose **Tools**, then **Folders using infoRouter Connect**.
2. To see one library only, choose it in **Library**. A library manager sees only the libraries they manage.
3. Click a folder to open it on its **Connect** tab.

Subfolders that follow the settings of a folder above them are listed too, since each can be changed on its own. A folder that was deleted with its settings still in place is shown as **A deleted folder, in the recycle bin**. The list shows 50 folders at a time: use **Previous** and **Next** to page through it.

<!-- screenshot: connect-enhance-window | The infoRouter Connect window for one document, with Summary and Keywords selected -->
