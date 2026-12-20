---
v9_status: reviewed
help_id: documents.uploading
---

# Uploading documents

You can add files to a folder in four ways: the **Upload** window, drag and drop, pasting, or a zip file. Open the folder first. You need the right to add documents there; if you don't have it, **New** and its items say why they are unavailable.

## Upload with the Upload window

1. Open the folder.
2. Choose **New › Upload** (++shift+u++).
3. In **Upload documents**, drop your files in the box or click it to choose them. You can add several, and **Add more files** adds others before you start.
4. To choose how the files are filed, open **Options** (see below).
5. Click **Upload**.

Files upload one at a time, with progress for each. **Cancel upload** stops the batch: files already uploaded stay, and the rest stay in the list, so clicking **Upload** again carries on where it stopped.

When you upload a single file, the **Document metadata** window opens next. All of it is optional:

| Field | What it is |
|---|---|
| **Name** | The document's name in infoRouter. |
| **Description** | A short description. |
| **Version comment** | A note saved with this first version. |
| **Update instructions** | Included in the e-mail subscribers receive. |
| **Keywords**, **Author**, **Source**, **Language** | Searchable details. |
| **Importance** | How important the document is. |
| **Document type** | The type, if your library uses them. |
| **Percent complete** and the completion date | The document's completion status. |

Click **Upload** to save these details, or **Next** first to set the document's security. If you click **Cancel**, the file stays uploaded without them.

### Upload options

**Options**, under the list of files, holds four choices that apply to every file in the batch. Left as they are, the library's defaults apply; closed, **Options** lists whatever you changed.

| Option | What it does |
|---|---|
| **Starting version number** | The number the document starts at, as major, minor and revision. Empty, it starts at 1.0.0. Major runs from 1 to 2400, minor and revision from 0 to 999. |
| **Creation date** | The date the document is recorded as created, for a file older than its upload. Empty, it is today. It cannot be later than today. |
| **Send mail to subscribers** | On by default: people subscribed to the folder get an e-mail about the new document. Turn it off to file quietly. |
| **Do not publish** | Keeps the first version unpublished, so only people allowed to see unpublished versions see it. |

These are the same choices the **Check in** window offers for a new version. They are not offered for drag and drop.

## Drag and drop

Drag files from your computer onto the document list of the open folder.

- **A folder** is uploaded with everything in it, and its subfolders are created in infoRouter, empty ones included. System files such as `.DS_Store` and `Thumbs.db` are left out quietly. Anything else infoRouter can't take, such as a name with characters it doesn't allow, is listed with the reason.
- **A zip file**: infoRouter asks whether to **Keep as a zip file** (stored as one .zip document, exactly as it is) or **Unpack into this folder** (the server extracts it and recreates its folders here; you set the import options next).
- **E-mail messages** (.msg, .eml): infoRouter asks how to file them and their attachments.
- **A file with the same name as a document checked out to you** is checked in as a new version, after you confirm (see [Checking documents out and in](check-out-and-check-in.md)).

## Paste

Copy a file in Finder or Explorer, take a screenshot, or copy some text. Then click in the document list and press ++ctrl+v++ (++cmd+v++ on a Mac), or choose **New › Paste from clipboard**. In **Paste from clipboard**, give the new document a name and click **Upload**.

This is your computer's clipboard. infoRouter's own clipboard, for moving documents between folders, is a different thing.

## Zip upload

**New › Zip upload** (++shift+z++) uploads a .zip and unpacks it on the server, recreating its folders. It is the quickest way to bring in a large set of files.

## When a name is already taken

If a document with the same name is already in the folder, **This name is already taken** shows both, **In infoRouter** and **Your file**, and offers:

- **Upload as a new version**: checks the document out, if needed, and continues on the check-in screen, where you set the version number and a comment. Not available while someone else has it checked out.
- **Keep both**: uploads yours as a new document with a numbered name, such as `Report (2).docx`.

When your file is exactly the same as the current version, the window says so: **This is the same file as the current version in infoRouter: the checksums match. A new version would change nothing.**

When more files follow, **Skip** leaves this one out and goes on with the rest.

## Limits

- **File types.** A folder can allow only certain file types. A file of another type is refused, with the reason.
- **File size.** Your administrator sets the largest single document. A larger file is refused before it is sent.
- **Large batches.** Up to 200 files and 1 GB in one go is an ordinary upload. Above that, infoRouter asks you to confirm, naming the count and size. Above 2,000 files or 5 GB, or a folder more than 10 levels deep, nothing is uploaded: use a .zip and **Zip upload** instead, or ask your administrator.

On a phone, **Upload** is available; drag and drop, paste and **Zip upload** are not.

## See also

- [Checking documents out and in](check-out-and-check-in.md)
- [Document versions](versions.md)
- [Creating documents](creating.md)
