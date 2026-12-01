---
v9_status: reviewed
help_id: admin.document-types
---

# Document types

A document type classifies documents by what they are, such as Invoice or Contract. A type can require a property set, so that documents of that type must have that property set filled in.

You define document types in the Control Panel, on the **Document Types** page in the sidebar. To open it you need the Administrator role (see [Users and roles](users-and-roles.md)). Only administrators create document types.

Users give a document its type in the Document Library: see [Document types, tags and keywords](../metadata/document-types-and-tags.md).

<!-- screenshot: admin-document-types | Document Types page with a few types in the grid (Invoice, Contract, Policy), one with a required property set -->

## The Document Types page

The grid lists every document type with its **Name**, **Description** and **Required property set**. Click a column heading to sort by it.

To find a type, type in the **Search by name or description…** box. Click the **×** in the box to clear it.

Each row has a menu at its right with **Edit**, **Show documents** and **Delete**. Double-clicking a row also opens it for editing.

## Create a document type

1. Click **Create document type**.
2. Enter a **Name**, up to 30 characters.
3. Optionally, enter a **Description**: what the type means, in a sentence. It holds up to 255 characters on one line; line breaks are turned into spaces.
4. Optionally, choose a **Required property set**. Documents of this type will then require that property set to be filled in. Choose **None** for no property set.
5. Click **Create**.

The list only offers property sets that already exist. If there are none yet, create one first (see [Property sets](property-sets.md)).

## Edit a document type

1. Open the row's menu and choose **Edit**, or double-click the row.
2. Change the **Name**, **Description** or **Required property set**.
3. Click **Save changes**. The button is available once something has changed.

!!! note
    A description cannot be cleared yet. If you empty the **Description** field and save, infoRouter keeps the existing description and says so.

If you close the window with unsaved changes, infoRouter asks before discarding them.

## See the documents of a type

Open the row's menu and choose **Show documents**. The **Documents using this type** window lists every document of that type, with its **Document** name and **Path**.

- To narrow the list, type in **Filter by document name…** and press Enter or click the search button.
- To give documents another type, select them, choose the new type from the list beside **change type to:**, and click **Apply**. Choose **Generic document (no type)** to remove their type.

A shortcut to a document carries a **Shortcut** tag. The server refuses to change the type of a document that is checked out, cut off or in a workflow. A row for such a document says why, for example **Can't change its type: checked out by Ann Lee, cut off and in the workflow Review**. When some of the selected documents would be refused, a note beside the button says how many (for example **2 documents will be refused**). If you click **Apply** anyway, infoRouter asks **Change the type anyway?** first. Confirm with **Change type** to change the rest.

Click **Close** when you are done.

## Delete a document type

1. Open the row's menu and choose **Delete**.
2. Confirm with **Delete document type**. This can't be undone.

If documents still use the type, infoRouter does not delete it and opens the **Documents using this type** window instead. Give those documents another type (or no type), as described above, then delete the type again.

## Import document types

You can create many document types at once from an Excel (.xlsx) or CSV file.

1. Click **Import**. The **Import Document Types** window describes the columns:
    - **Document Type Name** (required), for example Invoice.
    - **Description**, up to 255 characters.
    - **Required Property Set**: the name of an existing property set. Blank means none.
2. Click **Choose file** and pick your file.
3. Check the document types listed in the **Import document types** window. Rows without a name are listed as errors and skipped.
4. Click the import button, which names the count, for example **Import 3 Document Types**. A progress bar shows how far it has got.

When every row was created the window closes. If some rows failed, the **Status** column shows the reason for each, and **Download error report** saves the failed rows as a CSV file, so you can correct them and import them again.

## Export document types

Click **Export** and choose **Export to Excel** or **Export to CSV**. The file has the columns **Document Type Name**, **Description** and **Required Property Set**, so it can be imported again.

## See also

- [Document types, tags and keywords](../metadata/document-types-and-tags.md)
- [Property sets](property-sets.md)
- [Tags](tags.md)
- [Users and roles](users-and-roles.md)
