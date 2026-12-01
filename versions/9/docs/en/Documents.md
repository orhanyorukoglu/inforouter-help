---
v9_status: inherited
---

# Working with Documents

Whether you work in words, pictures, audio, or video, infoRouter can manage any type of document or file in its **native format**.

!!! tip "Universal File Support"
    Word processing documents, reports, forms, audio, video, artwork, photographs, engineering documents, drawings — virtually any file format can be stored and managed in infoRouter.

---

## Document Types

infoRouter supports six types of documents:

| Type | Description | Learn More |
|------|-------------|------------|
| :material-file-document: **Regular Documents** | Files created by desktop applications (Word, Excel, etc.) and uploaded to infoRouter | [Creating Documents](CreatingDocuments.md) |
| :material-file-code: **Template Documents** | HTML documents created using infoRouter Templates, can be rendered with other templates | [Form Templates](FormTemplatesIntro.md) |
| :material-file-link: **Document Shortcuts** | Links to documents in other locations, providing access without navigating to the original | [Document Shortcuts](DocumentShortcuts.md) |
| :material-link: **URLs** | Links to external or internal websites or pages | [URL Documents](URLs.md) |
| :material-language-html5: **HTML Documents** | Created using the built-in HTML editor, can be viewed as PDF | — |
| :material-email: **Email Documents** | Registered emails in EML format | [Office Add-in](OfficeAddin.md) |

---

## Regular Documents

Regular documents are typical files created by desktop applications such as Microsoft Word, Excel, PowerPoint, Adobe PDF, and more. These are uploaded to infoRouter where they can be managed, shared, and versioned.

:material-arrow-right: [Creating Documents](CreatingDocuments.md)

---

## Template Documents

Template documents are created directly inside infoRouter using the Templates feature. These documents:

- Are always HTML format
- Can be rendered with other templates
- Provide powerful form-based document creation

:material-arrow-right: [Form Templates](FormTemplatesIntro.md)

---

## Document Shortcuts

Shortcuts provide access to documents for users who cannot navigate to the original location. They can be created in any folder and point to any document in infoRouter.

:material-arrow-right: [Document Shortcuts](DocumentShortcuts.md)

---

## URL Documents

URLs are treated as documents and can be created in any folder. They point to external or internal websites or pages.

:material-arrow-right: [URL Documents](URLs.md)

---

## Email Registration

You can register emails in infoRouter through two methods:

| Method | Format | Notes |
|--------|--------|-------|
| **Web Interface** | EML files only | Upload like any other document |
| **MS Office Add-in** | MSG and EML | Register directly from Outlook |

!!! info "Email Processing"
    EML files are automatically parsed to extract email sections (sender, recipients, subject, body, attachments) and presented in the infoRouter email format.

!!! warning "Email Limitations"
    Email documents cannot be edited or checked out. They are read-only but can be copied, moved, deleted, and searched like other documents.

---

## Additional Resources

:material-download: [Capturing Documents with infoRouter (PDF)](https://www.infoRouter.com/downloads/V80/Capturing_Documents_with_infoRouter.pdf)

---

## See Also

- [Viewing Documents](ViewDocument.md)
- [Uploading Documents](documents/uploading.md)
- [Office Add-in](OfficeAddin.md)
- [Check In](documents/check-out-and-check-in.md) / [Check Out](documents/check-out-and-check-in.md)