---
v9_status: reviewed
help_id: documents.viewing
---

# Viewing documents

Most documents open right in the Document Library, in the viewer beside the list. You don't need the application that made the file. Files the viewer can't show are downloaded instead.

## Open a document

Click the document's name in the list. The viewer opens on the right and shows the document.

<!-- screenshot: documents-viewer-pane | A folder list on the left and a PDF open in the viewer on the right, with the viewer's toolbar and zoom buttons visible -->

Before the document opens, infoRouter checks that you may read it. If you may not, a window tells you why, and the viewer does not open.

What happens depends on the file:

| File | What happens |
|---|---|
| PDF, Word (.docx), OpenDocument text (.odt), Excel (.xlsx, .xls), OpenDocument spreadsheet (.ods), PowerPoint (.pptx) | Shown in the viewer. |
| Images (.png, .jpg, .jpeg, .gif, .webp, .svg, .bmp, .tif, .tiff) | Shown in the viewer. |
| Text, Markdown and web pages (.txt, .md, .htm, .html) | Shown in the viewer. |
| Data and log files (.json, .xml, .yaml, .yml, .sql, .log) | Shown as read-only text with syntax colouring. |
| E-mail messages (.eml, .email, .msg) | Shown with their headers and attachments. See [E-mail messages and attachments](e-mail-and-attachments.md). |
| A shortcut to another document | The document it points to opens. See [Shortcuts and web addresses](shortcuts-and-urls.md). |
| A web address (.url) | The address opens in a new browser tab. |
| Any other file type | Downloaded to your computer. |

Documents larger than 150 MB are not previewed. infoRouter says **is too large to preview. Downloading it instead.** and downloads the file.

## While a document loads

A large document can take a while to arrive. The viewer shows how much has arrived so far, for example **4.2 MB of 12.0 MB · 35%**. To give up, click **Stop loading** or press **Esc**. The viewer closes.

## Reading in the viewer

The bar above the document shows its file name and size, and buttons for what you can do with it:

- **Download**: the download icon saves the file to your computer. See [Downloading documents](downloading.md).
- **Add to clipboard**: the clipboard icon, to copy or move the document later. See [Copying and moving documents](copy-and-move.md).
- **Check out** or **Check in**. See [Checking documents out and in](check-out-and-check-in.md).
- **Edit**, for .txt, .md, .htm and .html documents. It checks the document out and opens it for editing. See [Editing documents](editing.md).
- **Edit in Word**, **Edit in Excel**, **Edit in PowerPoint** or **Edit in Visio**, to open an Office document in that application on your computer. Offered only when your server allows it and you may check the document out. While the application has the document, the viewer follows its saves and says **Showing the latest saved version of** the document.

The bar also tells you what you can't do:

- **Checked out by** a name: someone else has the document. You can read it, but it can't be changed until it is checked in. **Check out** and **Edit** are not offered.
- **Content locked**: an e-mail message. Its content can't be changed.
- **Cut off**: the document is cut off, so its content can't be changed. It can still be opened and downloaded.

If you are signed in as a guest, you can read and download only. The other buttons are not shown.

### PDF and TIFF documents

The toolbar shows the number of pages. Use **Zoom in**, **Zoom out** and **Reset zoom** to change the size. TIFF images also show their size in pixels.

### Spreadsheets

Each sheet has its own tab under the spreadsheet. Click a tab to show that sheet.

### Presentations

The slides are shown one under the other. The toolbar shows how many there are. Presentations with more than 300 slides show the first 300, for example **300 of 412 slides**.

### Previews may differ

Word, OpenDocument, Excel and PowerPoint files are drawn by the viewer, not by the application that made them. The viewer says **Preview may differ from the original document** (or **presentation**). To see the exact layout, download the file and open it in its application.

## When a document can't be shown

The viewer always offers a **Download** button for the file when it can't show it.

- **This document is empty**: the file has no content (0 bytes).
- **This file can't be shown as** a type: the file's content is not what its name says. It was probably renamed rather than converted. If the viewer recognises the real content, it offers a **Show it as** button to display it that way.
- **This document can't be displayed** or **This image can't be displayed**: the file may be damaged, or not the format its name says.
- **Preview not available for** a file type: the viewer can't show this kind of file.
- **This document could not be loaded**: the file could not be fetched. The server's reason is shown below.

## Move between the document and its details

The buttons at the top right of the viewer:

- **View properties** (the information icon): show the document's properties in the same pane. See [The properties panel](../metadata/properties-panel.md).
- **View document** (the eye icon): from the properties, go back to the document.
- **Open task**: shown when you opened the document from a task. It takes you back to that task.
- **Collapse**: fold the viewer to a narrow strip at the edge of the screen, to give the list more room. Click **Show viewer** to bring it back.
- **Close**: close the viewer. **Esc** does the same.

To make the viewer wider or narrower, drag its left edge.

On a narrow screen the viewer covers the list, and **Collapse** is not shown.

## See also

- [Downloading documents](downloading.md)
- [Editing documents](editing.md)
- [Checking documents out and in](check-out-and-check-in.md)
- [E-mail messages and attachments](e-mail-and-attachments.md)
- [Document versions](versions.md)
