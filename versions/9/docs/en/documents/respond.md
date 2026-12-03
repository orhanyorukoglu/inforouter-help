---
v9_status: reviewed
help_id: documents.respond
---

# Responding to a document

**Respond** writes a reply to a document, such as a letter or an e-mail you received, from a Word or Markdown template. Template fields named after the document's custom properties start filled in with its values, so you don't type the sender's name or the date again.

When you save the reply, infoRouter also:

- copies the document's custom properties onto the reply, so the reply can be found by the same properties, and
- links the reply to the document as **Related**. Both documents list the link under **Associations** in their properties.

## Respond to a document

1. Select one document in the list. **Respond** appears in the toolbar only when exactly one document, and nothing else, is selected.
2. Click **Respond**.
3. In **Respond with a template**, open the folders to find the template, or type in **Filter templates**. Each template shows its kind.
4. Click the template, then click **Use template**. You can also double-click it.

The line above the list says what to expect:

- **Fields named after the document's custom properties are filled in for you.**
- If the document has no custom properties, the line says so. You can still respond with any template, and fill in every field yourself.

Only **Word** and **Markdown** templates can be used. An HTML form is not filled in from a document: to use one, choose **New › From template** instead (see [Creating documents](creating.md)).

<!-- screenshot: respond-picker | The library with one document selected, the Respond with a template window open over it, a Word template highlighted -->

## Fill in a Word reply

**New document using a Word template** opens with the template's fields. A box at the top says **Responding to** the document, and how many fields were filled in from its custom properties. **Left for you to fill in** lists the fields that weren't. Each filled-in field is marked **From the letter**.

1. Check the values that were filled in, and fill in the rest. Fields marked * are required.
2. **Save in** shows the folder the reply goes to: the folder of the document you are answering. Click **Change…** to choose another folder in **Save the response in**.
3. Change the **Document name** if you need to. It starts with the name of the document you are answering, followed by **-response**, so the reply sorts beside it: a reply to **WCC-001.pdf** is **WCC-001-response.docx**. If that name is already in the folder, the next free number is added (**WCC-001-response2**, **WCC-001-response3**, and so on). The reply is saved as a Word (.docx) document.
4. Click **Save**.

infoRouter puts your values into the template, saves the reply in the folder, copies the properties and adds the link. It then opens the folder and the reply.

If the folder doesn't accept Word documents, the reason is shown under **Save in** and **Save** stays off until you choose another folder. If a document with the same name is already in the folder, infoRouter asks you for a different name.

<!-- screenshot: respond-word-form | The New document using a Word template window answering a letter, with the Responding to box and several fields marked From the letter -->

## Fill in a Markdown reply

A Markdown template opens on the fill-in screen. The **Responding to** box shows what was filled in from the document, as for a Word reply.

- **Change folder…** chooses another folder for the reply.
- **Create document** opens **Document metadata**, then saves the reply as a Markdown document in the folder.
- **Continue in editor** opens the filled-in text in the Markdown editor, so you can change it before you save.

The reply is named as a Word reply is, from the document you are answering (**WCC-001-response.md**, then **WCC-001-response2.md** and so on), whatever name the template would give a new document. Either way, the reply gets the document's properties and the **Related** link when it is saved. **Save as Word** is not offered when you respond.

## When no fields match

If none of the template's fields are named after the document's custom properties, infoRouter asks **No fields match** before you fill anything in. It may be the wrong template.

- **Choose another template** goes back to the list.
- **Fill in anyway** opens the template with every field empty.

This is not asked when the document has no custom properties at all.

## What gets filled in

A template field is filled in when its name is the name of one of the document's custom property fields. Capitals don't count, and a space is the same as an underscore: a field called **Sender name** takes the value of the property field **SENDER_NAME**. A field can also start with the property set's name, for a document that holds two sets with the same field name.

- If a property set has more than one row on the document, the first row is used. The reply window says so.
- A template field set to today's date starts on today's date.

**Replying to an e-mail.** An e-mail stored in infoRouter carries who sent it and when. Those values stand in for the fields **SENDER_NAME**, **SENDER_EMAIL** and **CORRESPONDENCE_DATE**, unless the e-mail also has a property set that fills them. The e-mail's own details are not copied onto the reply.

For how to name fields when you build a template, see [Word and Markdown templates](../templates/word-and-markdown-templates.md).

## If something isn't carried over

The reply is saved first. If copying the properties or adding the link is then refused, the reply stays where it is and infoRouter says **created, but not everything was carried over**, followed by the server's reason. You can add the missing properties to the reply yourself (see [Custom property sets](../metadata/property-sets.md)).

Respond is not offered on a phone.

## See also

- [Creating documents](creating.md)
- [Templates](../templates/overview.md)
- [Word and Markdown templates](../templates/word-and-markdown-templates.md)
- [E-mail and attachments](e-mail-and-attachments.md)
- [Custom property sets](../metadata/property-sets.md)
