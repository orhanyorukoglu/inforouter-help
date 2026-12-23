---
v9_status: reviewed
help_id: documents.e-mail-and-attachments
---

# E-mail and attachments

You can file e-mail messages in the Document Library as documents. infoRouter recognises a file as an e-mail by its extension: **.msg** (Outlook), **.eml** or **.email**.

An e-mail is filed as a record of what was sent, with its attachments inside it. Often what you want is only the attachment, such as the invoice a message carried. infoRouter lets you file either one, or both.

## Add an e-mail to a folder

1. Drag one or more e-mails from your mail program or your desktop into the document list of a folder.
   You can also paste them into the list (++ctrl+v++, or ++cmd+v++ on a Mac).
2. infoRouter reads the e-mails to see whether they carry attachments.
    - If none of them does, they are uploaded straight away, with no question.
    - If at least one does, the **Add an email** window opens (**Add 2 emails**, and so on, for several).
3. Choose what to add:

    | Choice | What happens |
    |---|---|
    | **The email, with its attachments** | Each e-mail is filed as one document, exactly as it was sent. |
    | **The attachments only** | Each attachment becomes a document of its own. The e-mail itself is not filed. |

    **The email, with its attachments** is selected first, so pressing ++enter++ files the e-mail.

4. **Cancel** uploads nothing, including any other files you dropped with the e-mails.

<!-- screenshot: email-drop-choice | The "Add an email" window for one dropped .msg file with three attachments, all ticked -->

While a large e-mail is still being read, the window opens early and shows **Checking for attachments…**. The choices wait until the reading is done.

If you dropped other files together with the e-mails, the window says so. Those files are uploaded as usual, whichever choice you make.

### Choosing attachments from one e-mail

When you drop a single e-mail, its attachments are listed under **Or only the attachments you choose**, all ticked, with their size. Untick the ones you don't want. The count shows how many are chosen, for example **2 of 3 chosen**. Then click **Add 2 attachments** (the button names the number). Each chosen attachment becomes a document of its own.

### What "attachments only" leaves out

- **Images that are part of the message itself**, such as a logo in a signature, are not treated as attachments. They are left out and not listed.
- **An e-mail without attachments** is filed as itself.
- **A file that cannot be read as an e-mail** is filed as it is.

infoRouter tells you when one of the last two happened.

If two attachments have the same name (for example, two e-mails each carrying `invoice.pdf`), the second is numbered: `invoice (2).pdf`. Attachments then go through the same checks as any uploaded file: the folder's rules, the size limit, your rights, and the question about names already in the folder (see [Uploading documents](uploading.md)).

### E-mails with the same name

An e-mail dragged from a mail program is usually named after its subject, so two e-mails with the same name are common. An e-mail is never added as a new version of another one. If the name is already taken in the folder or in the same drop, the e-mail is filed under the next free numbered name, such as `Invoice (2).msg`.

!!! note "Outlook for Mac"
    Some browsers on a Mac cannot receive e-mails dragged from Outlook for Mac. infoRouter then shows **Can't drop this here**. Use Safari, or drag the e-mails to your desktop first and drop the saved files into the list.

!!! warning "Apple Mail"
    Do not drag e-mails straight from Apple Mail into infoRouter. In Safari, a fault in the browser can close the page and the e-mail may not be filed. Drag the e-mails to your desktop first, then drop the saved files into the list.

## Open an e-mail and its attachments

When you open an e-mail in the viewer, its attachments are listed under its headers, with a count such as **3 attachments**. Images that are part of the message itself are not listed.

- To download one attachment, click it.
- To file attachments in the library, click **Save to library…**.

## See the other e-mails in a conversation

infoRouter links the e-mails of one conversation as they are saved. To see them, click the arrow at the left of an e-mail's row in the document list. If other e-mails of its conversation are in the library, they are listed under **Other emails in this thread**, oldest first, each with its description, folder and date. Click a name to open that e-mail in the viewer. You stay in the same folder.

To fold the list away, click **3 other emails in this thread** (the button names the number). If nothing is listed, no other e-mail is linked. E-mails saved before infoRouter 9.0.330 are not linked. The links are also under **Associations** in the e-mail's properties: see [Associations](../metadata/properties-panel.md#associations).

## Save attachments to the library

1. Open the e-mail and click **Save to library…** above its attachments.
2. In the **Save attachments** window, check the folder under **Save to**. It starts at the folder that holds the e-mail. To choose another, click **Change…**, pick a folder, and click **Choose**.
3. Tick the attachments you want. All are ticked to start with. The checkbox above the list ticks or clears them all.
4. Click **Save attachment**, or **Save 3 attachments** when you chose several.

Each chosen attachment becomes a document of its own in that folder, linked to the e-mail as **Related**. Both list the link under **Associations** in their properties, so you can go from one to the other. The content of the e-mail is not changed.

<!-- screenshot: save-attachments | The "Save attachments" window from an open .msg e-mail, Save to showing a folder path, two of three attachments ticked -->

The attachments are saved one at a time. Each row shows **Saving**, then **Saved** or **Failed**. While saving, the **Cancel** button becomes **Stop**. It cancels the attachment being saved and the ones after it; attachments already saved stay saved, and the window stays open.

### When a name is already taken

If the folder already has a document with an attachment's name, the **This name is already taken** window asks what to do:

- **Upload as a new version**: adds the attachment as a new version of that document, through the check-in screen.
- **Keep both**: saves the attachment under a free numbered name. The row then shows **Saved as "name"**.
- **Skip** (or **Cancel** for the last attachment): leaves this attachment out. The row shows **Skipped**.

### When something fails

If any attachment fails, the window stays open. Each failed row shows the reason. Attachments already saved stay ticked and locked, so clicking the save button again tries only the ones that failed or were not reached.

When everything went through, the window closes and a message says how many attachments were saved and where. If an attachment was saved but could not be linked to the e-mail, the message says so and gives the reason. You can add the link yourself: see [Associations](../metadata/properties-panel.md#associations).

## Changing a filed e-mail

An e-mail's content can't be changed: it cannot be checked out, edited, or given a new version. You can still rename it and change its properties. See [Checking documents out and in](check-out-and-check-in.md).

## See also

- [Uploading documents](uploading.md)
- [Viewing documents](viewing.md)
- [Checking documents out and in](check-out-and-check-in.md)
