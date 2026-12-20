---
v9_status: reviewed
help_id: library.views-and-columns
---

# Views, columns and filters

The documents pane lists what is in the folder you opened. You can show it as a list or as thumbnails, sort it by a column, choose how many items each page shows, and filter it.

## Switch between list and thumbnails

The view buttons sit at the bottom left of the documents pane, beside the page size:

- **List view**: one row per folder and document, with columns.
- **Thumbnail view**: a grid of tiles with a picture of each document.
- **Review view**: offered in a library folder. It walks through the folder's documents one at a time. See [Review view](review-view.md).

The highlighted button is the view you are in. infoRouter remembers your choice in this browser, also after you sign out. Review view is the exception: next time, you start in the list.

Switching views keeps you on the same page of the list.

<!-- screenshot: library-view-buttons | documents pane footer with the List view, Thumbnail view and Review view buttons, Rows: 20 and "Showing 1–20 of 57 items" -->

## The list view

A folder shows these columns:

| Column | What it shows |
|---|---|
| **Name** | The folder or document name. |
| **Size** | The file size of a document. |
| **Created** | When the item was created. Point at the date to see it in full, with the time. |
| **Modified** | When the item was last changed. Point at the date to see it in full, with the time. |
| **Owner** | Who owns the item. |
| **Status** | What is going on with a document, for example **Checked out**, **Unpublished**, **Needs review**, **Enhancing** or the stage of its workflow. A classified document shows its marking here too, for example **Classified:** followed by the level on hover. In search results it also says where the match was found (see [Search overview](../search/overview.md)). When not all fit, the rest are counted as **+N**. |

Search results and your own lists (for example your checked-out documents or your recycle bin) also have a **Path** column: the folder each item is in. The path is a link: click it to open that folder (from search results, this closes the search). In the recycle bin the column is called **Original path** and is not a link. After an advanced search by a custom property set, each field of that set gets a column too.

The columns are fixed: there is no choice of which columns to show. You can change how wide they are by dragging the edge between two column headers.

### Sort the list

1. Click a column header to sort by that column, A to Z or oldest first.
2. Click the same header again to reverse the order.

The sorted column is underlined and shows an arrow for the direction. A folder starts sorted by **Name**, A to Z. The custom property columns of a search cannot be sorted.

### Fold the Path column

Long paths can take the room the names need. To fold the **Path** column to a narrow strip:

1. Click **Collapse column** at the right of the **Path** header.
2. To bring it back, click the strip's button (**Show Path**).

infoRouter remembers this in your browser, separately for search results and for each of your own lists.

## The thumbnail view

Each tile shows the document's thumbnail, or the icon of its file type when it has none, with the name underneath. Folders show a folder icon. You can choose or remove a document's thumbnail in its properties; see [Change a document's thumbnail](../metadata/properties-panel.md#change-a-documents-thumbnail).

- **Click a folder tile** to open the folder.
- **Click a document tile** to select it.
- **Click a document's picture** to open it in the viewer. For an image, the picture opens a larger preview instead (see below).
- **Double-click a tile** to open it.
- **Tick the box** at the top left of a tile to add it to the selection.
- **Click ☰** at the bottom right of a tile for the same actions as the row menu in the list view.

Point at a document, or move to it with the keyboard, to see its full name, file type and size, the date it was last changed, its owner, who has it checked out and its workflow stage.

A checked-out document has a red border and a lock. A document infoRouter Connect is still working on says **Enhancing**. Cut-off and expired items show that on their tile.

<!-- screenshot: library-thumbnail-view | documents pane in Thumbnail view on a folder of scanned images and Office files, one tile checked out, pointer over one tile showing its details -->

### Preview an image

Click the picture of an image document. The preview window shows the image at up to its real size, with its name as the title. From there:

- **Download** saves the file.
- **Close** returns to the folder.

Images larger than 150 MB are not previewed: download them to open them in an image viewer.

## Rows per page

At the bottom of the pane, **Rows:** (**Tiles:** in thumbnail view) sets how many items one page shows: **10**, **20**, **50** or **100**. The default is 20. Beside it, infoRouter shows which items you are looking at, for example **Showing 1–20 of 57 items**.

When there is more than one page, use **First page**, **Previous page**, **Next page** and **Last page** at the bottom right.

## Filter the folder

The filter narrows the list to what is in this folder. It does not look in subfolders. To search the whole library, see [Advanced search](../search/advanced-search.md).

1. Click **Show filters** above the list.
2. Fill in one or more of:
    - **Containing text**: words in the document's content.
    - **Named**: words in the name.
    - **Search for**: **Documents or folders**, **Documents only** or **Folders only**.
    - **Document types**: one of the library's document types, or **Any**.
    - **Format**: a file format, or **Any**. The most used formats are listed first, under **Common formats**.
3. Click **Filter**, or press Enter in a text box.
4. A **Filter XML preview** window shows the request. Click **Execute filter**.

While a filter is on, the toolbar says so, for example **2 filters active**, and lists what you filtered by, even when the filter bar is hidden. The page count then counts matching items.

If nothing matches, the list says **No documents match the current filter.** Nothing has been removed from the folder. Click **Edit filter** to change it.

To see the whole folder again, click **Reset** in the filter bar, **Clear filters** (×) in the toolbar, or **Clear filter** under an empty result.

## Export the list

To keep the list or work on it in a spreadsheet, choose **Export list** from the **Tools** menu. infoRouter saves the page you are looking at as a CSV file named after the folder, or **Search results.csv** for a search.

The file has one row per folder and document, in the order shown, with each item's kind, name, path, size in bytes, creation and modification dates, owner, who has it checked out, and description. It holds only the current page: to export more at once, set **Rows** to **100** first.

## See also

- [Folders](folders.md)
- [Review view](review-view.md)
- [Viewing documents](../documents/viewing.md)
- [Advanced search](../search/advanced-search.md)
