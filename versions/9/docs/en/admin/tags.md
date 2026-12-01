---
v9_status: reviewed
help_id: admin.tags
---

# Tags

Tags are short labels that users put on documents, for example **Approved** or **Release 2**. When users tag a document in the Document Library, its tag picker suggests a list of tags. The **Tags** page in the Control Panel is where you set that list and its order.

!!! note "Who can use this page"
    **Tags** is for system administrators only: the built-in sysadmin account and members of the Administrators group.

To open it, choose **Tags** under **Settings** in the Control Panel's sidebar.

<!-- screenshot: admin-tags | Control Panel, Tags page with a list of five tags and the New tag field -->

## What the list does

- The tags appear in the Document Library's tag picker in the order shown here.
- The list holds suggestions only. Users can still type a tag that isn't listed.
- Removing a tag from the list takes it off the picker only. Documents that already carry it keep it.

The line under the page title says how many tags are in the list, for example **5 tags**. If the list is empty, the page says **No tags yet** and the tag picker offers no suggestions.

In earlier versions the tags were kept in a file on the server (`tagdefs.xml`). In version 9 they are kept in the database and edited on this page.

## Add a tag

1. Type the tag in **New tag**.
2. Click **Add**, or press Enter.

The new tag goes to the end of the list, marked **New** until you save.

A tag can be up to 128 characters long and can hold letters, digits, spaces, underscores and dashes. Each tag can be in the list only once; capitals don't make a difference, so **Draft** and **draft** count as the same tag.

## Change the order

Open the tag's menu (☰) and choose **Move up** or **Move down**. The first tag in the list is the first one the tag picker suggests.

## Remove a tag

Open the tag's menu (☰) and choose **Remove**.

## Save your changes

Additions, removals and reordering are not saved until you click **Save** in the bar at the bottom of the page. The bar counts your changes, for example **3 unsaved changes**. Click **Discard** to go back to the saved list.

infoRouter saves the whole list at once. If it refuses the list, nothing is changed and the reason is shown.

If you try to leave the page with unsaved changes, infoRouter asks **Leave without saving?**. Choose **Discard changes** to leave, or **Keep editing** to stay. The refresh button is unavailable while you have unsaved changes.

## Applying tags to documents

Users tag documents in the Document Library. See [Document types and tags](../metadata/document-types-and-tags.md).
