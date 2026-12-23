---
v9_status: reviewed
help_id: admin.mime-types
---

# MIME types

A MIME type is the standard name for a kind of file, for example `application/pdf` for a PDF file. infoRouter keeps a list that maps each file extension to its MIME type. The **MIME Types** page in the Control Panel shows that list.

!!! note "Who can use this page"
    **MIME Types** is for system administrators only.

To open it, choose **MIME Types** under **Settings** in the Control Panel's sidebar.

<!-- screenshot: admin-mime-types | Control Panel, MIME Types page with the list sorted by Extension -->

## What the page shows

The line under the page title says how many MIME types the server has, for example **412 MIME types**. The list has three columns:

| Column | What it means |
|---|---|
| **Extension** | The file extension, for example **.pdf**. |
| **MIME type** | The MIME type infoRouter maps that extension to. |
| **Description** | A description of the file type, or **-** when there is none. |

The list is for viewing only. The Control Panel cannot add, change or remove a MIME type. Your own MIME types go in the file `config\mimetypes.custom.xml` in infoRouter's application folder on the server, as in version 8.

## Find a MIME type

Type in the **Search extensions or types…** box. The list keeps the rows whose extension, MIME type or description contains what you typed. Under the list, a line such as **Showing 3 of 412 MIME types** says how many rows match. If nothing matches, the page says **No MIME types match**.

## Sort the list

Click a column heading to sort by that column. Click it again to reverse the order. The list opens sorted by **Extension**. infoRouter remembers the column and direction you chose in this browser.

## Load the list again

The time the list was loaded is shown at the top right, after **Last updated:**. Click the refresh button beside it to load the list from the server again.

If the list can't be loaded, the page says **Couldn't load MIME types**, followed by the server's reason. Click **Try again** to retry. The button is not offered when the server refused the request.

## See also

- [Control Panel overview](overview.md)
- [Application settings](settings.md)
