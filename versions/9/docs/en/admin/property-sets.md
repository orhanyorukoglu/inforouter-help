---
v9_status: reviewed
help_id: admin.property-sets
---

# Property sets

A property set is a group of fields, such as Invoice Number and Due Date, that people fill in on documents, folders or users. Document types are built on them: a document type can require a property set (see [Document types](document-types.md)).

You define property sets in the Control Panel, on the **Property Sets** page in the sidebar. To open it you need the Administrator role (see [Users and roles](users-and-roles.md)). Only administrators create property sets. The Document Library has no place to define them.

People fill in property sets in the Document Library: see [Property sets](../metadata/property-sets.md).

<!-- screenshot: admin-property-sets | Property Sets page with a few sets in the grid (Invoice_Data, Contract_Info, Employee), one restricted to a library, one private -->

## The Property Sets page

The grid lists every property set with:

| Column | What it shows |
|---|---|
| **Display name** | What people see. A set the server manages has a **System** tag. |
| **Name** | The set's internal name, which other apps, imports and exports refer to. |
| **Applies to** | **Documents**, **Folders** and/or **Users**. |
| **Libraries** | **All libraries**, or the libraries the set is limited to. |
| **Private** | **Yes** or **No**. |

Click a column heading to sort by it. To find a set, type in the **Search property sets…** box. It matches both the display name and the name.

Each row has a menu at its right with **Manage fields**, **Edit**, **Copy** and **Delete**.

### System property sets

Some property sets are managed by the server, such as the one infoRouter fills in on e-mail messages. They carry the **System** tag. They can be viewed and copied, not changed: their menu offers **View fields** and **Copy** only. To make a set like one of them, copy it and change the copy.

## Create a property set

1. Click **Create property set**.
2. Enter a **Name**, for example Invoice_Data. infoRouter uses it internally, and it can't be changed later. It must:
    - start with a letter, followed by letters, digits and underscores (a space you type becomes an underscore),
    - be no longer than 30 characters,
    - not be a reserved database word, such as SELECT or TABLE,
    - not be the name of another property set.
3. Enter a **Display name**: what people see, up to 100 characters. infoRouter suggests one from the name until you type your own.
4. Under **Applies to**, check **Documents**, **Folders** and/or **Users**.
5. If the set applies to documents or folders, choose where it can be used. **All libraries** is on by default. Turn it off and check the **Libraries** the set is limited to. You must check at least one.
6. Turn on **Private** if only administrators should see the set.
7. Click **Create**.

A new set has no fields yet, so the **Fields** window opens next. Add the fields as described below.

## Manage the fields of a set

Open the row's menu and choose **Manage fields**. The **Fields** window lists the set's fields with their **Name**, **Display name**, **Type**, **Shown as** and **Required**. They are listed in the order they appear on a form, until you click a column heading to sort by it.

<!-- screenshot: admin-property-set-fields | Fields window of a property set with four fields: a text box, a date, a drop-down list and a lookup list -->

### Create a field

1. In the **Fields** window, click **Create field**.
2. Enter a **Field name**, for example Due_Date. The same rules apply as for a set's name (a letter first, then letters, digits and underscores, up to 30 characters, no reserved database word), and no other field in the set may have it. It can't be changed later.
3. Enter a **Display name**: what people see, up to 100 characters.
4. Choose the **Type** of value:
    - **Text**
    - **Number**
    - **Date**
    - **Yes or no**
5. Choose how the field is **Shown as**:
    - **Text box**: people type the value.
    - **Drop-down list**, **List** or **Option buttons**: people choose from options you define (see [Define a field's options](#define-a-fields-options)).
    - **Checkbox**
    - **Lookup list**: people choose from values read from an external database (see [Lookup fields](#lookup-fields)).
6. For a **Text** field, set the **Maximum length**, 1–255 characters. The default is 255.
7. Optionally, set the **Display order**: the field's place on the form.
8. Turn on **Required** if users must fill in this field.
9. Click **Create field**.

### Edit a field

infoRouter can't change a field in place. To apply your changes it deletes the field and creates it again, so **every value already stored in the field is lost**.

1. In the **Fields** window, open the field's menu and choose **Edit**.
2. Change the **Display name**, **Type**, **Shown as**, **Maximum length**, **Display order** or **Required**. The **Field name** can't be changed.
3. Click **Save changes**. The button is available once something has changed.
4. Confirm with **Recreate field**.

The field keeps its options. If recreating the field fails, infoRouter puts the original field back, but empty: its stored values were already deleted.

If you change a field to **Lookup list**, the **Lookup source** window opens next so you can set where it reads its values.

### Delete a field

1. In the **Fields** window, open the field's menu and choose **Delete**.
2. Confirm with **Delete field**.

!!! warning "This can't be undone"
    Every value stored in the field is deleted with it.

### Define a field's options

Fields shown as **Drop-down list**, **List** or **Option buttons** offer a fixed set of options.

1. In the **Fields** window, open the field's menu and choose **Manage options**. (From the **Edit field** window, **Manage options** opens the same list.)
2. Type a value in **Enter option value** and click **Add**, or press Enter. Repeat for each option.
3. To remove an option, click the **×** beside it.
4. Click **Close**.

Options are added and removed at once; there is nothing to save.

### Lookup fields

A field shown as **Lookup list** reads its values from an external database, with a SQL query you write. The rows the query returns become the field's choices.

When you create a lookup field, the **Create field** window has a **Lookup source** section. To change the source of an existing lookup field, open its menu in the **Fields** window and choose **Lookup source**.

1. Choose the **Database**: **SQL Server**, **MySQL** or **Oracle**.
2. Enter where it is:
    - For SQL Server and MySQL: the **Server** and the **Database name**. For MySQL, also the **Port**, a number from 1 to 65535.
    - For Oracle: the **Service name**.
3. Enter the **User name** and **Password** infoRouter signs in to the database with.
4. Enter the **SQL**: a SELECT statement, for example `SELECT Code, Name FROM Categories ORDER BY Name`.
5. Click **Create field**, or **Save** in the **Lookup source** window.

infoRouter never returns a saved password. When you change a lookup source, enter the password again.

If the field is created but its lookup source is not saved, infoRouter says so. Set the source afterwards from the field's menu, **Lookup source**.

## Edit a property set

1. Open the row's menu and choose **Edit**.
2. Change the **Display name**, **Applies to**, **All libraries** and **Libraries**, or **Private**. The **Name** cannot be changed after creation.
3. Click **Save changes**. The button is available once something has changed.

To change the fields, use **Manage fields** instead.

## Copy a property set

Copying creates a new property set with the same settings and fields, including the fields' options. It also works for system property sets.

1. Open the row's menu and choose **Copy**.
2. The **Copy property set** window is filled in from the original. The name ends in _Copy and the display name in (Copy). Change them and the other settings as needed.
3. Click **Copy**.

The **Fields** window of the new set opens next, so you can adjust its fields. If some fields could not be copied, infoRouter names them.

## Delete a property set

1. Open the row's menu and choose **Delete**.
2. Type the set's name to confirm.
3. Click **Delete property set**.

!!! warning "This can't be undone"
    Every value stored with this set on documents, folders and users is deleted with it.

## Import property sets

You can create many property sets, with their fields and options, from an Excel (.xlsx) file.

1. Click **Import**. The **Import Property Sets** window describes the file. It needs a sheet named **Property Fields**, with one row per field. Rows with the same library and set name make one set. The columns are:
    - **Library** (required): the libraries the set is limited to, separated by |. Blank makes the set global. Keep it the same on every row of a set.
    - **Property Set Name** (required).
    - **Property Set Caption**: the display name. Blank means the set name.
    - **Applies To**: Documents, Folders and/or Users, for example "Documents | Folders". Blank means Documents.
    - **Private**: Yes or No. Blank means No.
    - **Field #**: the order of the field. Blank means next.
    - **Field Name** (required). Blank defines a set with no fields.
    - **Field Caption** (required).
    - **Data Type**: CHAR, NUMBER, DATE or BOOLEAN. Blank means CHAR.
    - **Length**: 1–255. Blank means 255.
    - **Control Type** (required): TEXT BOX, COMBO BOX, CHECK BOX, RADIO BUTTON, LOOKUP or LIST BOX.
    - **Combo Box Options**: choices separated by |, for combo, list and radio controls.
    - **Required**: Yes or No. Blank means No.

    Click **Download template** for a file to fill in.
2. Click **Choose file** and pick your file.
3. The **Import custom property sets** window lists the sets found, with their fields. Uncheck any you don't want. Rows that could not be read are listed and skipped.
    - If a library in the file doesn't match an existing library, that set is skipped unless you check **Create unmatched property sets as global**.
    - A set that already exists is skipped unless you check **Add the file's fields to the existing sets instead (their settings are not changed)**.
4. Click the import button, which names the count, for example **Import 3 property sets**. A progress bar shows how far it has got.

When it finishes, the window shows **Import complete** and the result for each set, with the reason for any that failed or had problems. Click **Close**.

Lookup sources are not part of the file. Set them afterwards from each lookup field's menu, **Lookup source**.

## Export property sets

Click **Export** and choose **Export to Excel** or **Export to CSV**. The file has one row per field, with the same columns as the import, and a row for each set without fields. An Excel export can be imported again.

## See also

- [Document types](document-types.md)
- [Property sets in the Document Library](../metadata/property-sets.md)
- [Property set examples](../metadata/property-set-examples.md)
- [Users and roles](users-and-roles.md)
