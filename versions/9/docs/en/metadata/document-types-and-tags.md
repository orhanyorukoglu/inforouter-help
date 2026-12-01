---
v9_status: reviewed
help_id: metadata.document-types-and-tags
---

# Document types, tags and keywords

Three things help you sort and find documents:

- A **document type** says what kind of document it is, for example an invoice or a contract. A document has one type. Without one it is a **Generic document**.
- A **tag** marks a version of a document, for example **Approved**. A document can collect many tags over its versions, and infoRouter records who applied each one and when.
- **Keywords** are words or short phrases you attach to a document to describe it.

Your administrator defines the document types and the system tags in the Control Panel (see [Document types](../admin/document-types.md) and [Tags](../admin/tags.md)). In the Document Library you apply them.

## Where to see them

Open a document and look on the **Properties** tab of the viewer pane. There are three cards: **Document type**, **Keywords** and **Tags**. Like most cards there, they start closed. Click a card's title to open it.

- **Document type** shows the type, its **Description** if it has one, and the **Required property set** if the type needs one.
- **Keywords** lists the keywords, or **No keywords**.
- **Tags** lists every tag on the document, oldest first. Each shows the version it was applied to (for example **v2.0**), who applied it and when. A tag applied by a workflow also shows the workflow's name and step.

<!-- screenshot: doc-type-tags-cards | Properties tab of one document with the Document type, Keywords and Tags cards open, a type with a description, three keywords, two tags -->

## Set the document type of one document

1. Open the document and, on the **Properties** tab, click **Edit** on the **Document type** card.
2. Choose a type from **Document type**. Choose **Generic document** to remove the type.
3. If the type needs a custom property set that the document does not have yet, its fields appear below, under **This document type requires the following custom property set:**. Fill in at least one field.
4. Click **Save**.

If the document already has the required property set, the card says so and leaves its values alone. Change them in the **Custom properties** card (see [Property sets](property-sets.md)).

If the property set is saved but the type is refused, infoRouter tells you. The property set stays on the document. Click **Save** again to retry the type.

## Set the document type of several documents

1. In the list, select the documents, folders, or both.
2. Choose **Document type** from the **Advanced** menu, or press ++alt+t++.
3. In the **Set document type** window, choose a type from **Document type**. **Generic (clear assignment)** removes the type.
4. Click **Apply**.

When you select folders, infoRouter looks through them and their subfolders first, and tells you how many documents it will change. Every document found gets the type.

A type that needs a custom property set is marked **(requires custom properties)** in the list, and can't be applied from this window: those values differ from document to document. Set such a type on each document from its **Properties** tab instead.

When it finishes, infoRouter tells you how many documents were changed, and the reason if some could not be.

<!-- screenshot: set-document-type-window | Set document type window with three documents selected and the Document type list open -->

## Apply a tag

1. In the list, select the documents, folders, or both.
2. Choose **Tag** from the **Advanced** menu, or press ++alt+g++.
3. In the **Set tag** window, choose a tag from **System tag**, or type one in **Tag**. **System tag** appears only when your administrator has defined tags.
4. Click **Apply**.

A tag is 1 to 128 characters: letters, digits, underscore, hyphen or space. It is applied to the latest version of each document only.

As with document types, selected folders and their subfolders are searched for documents first, and every document found is tagged.

## Remove a tag

1. Open the document and open the **Tags** card on the **Properties** tab.
2. Click the **×** on the tag.
3. Confirm with **Remove**.

## Add, change or remove keywords

Open the document and use the **Keywords** card on the **Properties** tab.

- **Add a keyword:** click **Add**, type the keyword and press ++enter++ (or click the tick). ++esc++ cancels.
- **Change a keyword:** click the pencil on it, change the text and press ++enter++.
- **Remove a keyword:** click the **×** on it and confirm with **Remove**.

A keyword can contain spaces, so a phrase stays one keyword. It cannot contain a comma or a vertical bar (**,** or **|**), it can be up to 128 characters, and the same keyword can't be on a document twice.

!!! note "Guests"
    When you are signed in as a guest, you can see a document's type, keywords and tags but not change them.

## Keyboard shortcuts

| Action | Keys |
|---|---|
| Set document type | ++alt+t++ |
| Set tag | ++alt+g++ |

See [Keyboard shortcuts](../get-started/keyboard-shortcuts.md).

## See also

- [Properties panel](properties-panel.md)
- [Property sets](property-sets.md)
- [Searching](../search/overview.md)
