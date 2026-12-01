---
v9_status: reviewed
help_id: search.quick-search
---

# Quick search

Quick search finds documents from the search box at the top of the Document Library. Type a few words, a name or an ID, and click **Search**. It always looks in every library you can see, not only the folder you have open.

For several criteria at once (dates, properties, status and more), use [Advanced search](advanced-search.md) instead.

## Run a quick search

1. Check the mode at the start of the box. It says what the search will look at:
    - **By content**: the text inside documents. The box starts in this mode.
    - **By name**: document names.
    - **By ID#**: one document or folder by its ID.
2. To change the mode, click it to move to the next one, or choose one from the menu beside **Search**.
3. Type what you are looking for. The box's hint text matches the mode: **Search by document contents**, **Search by document name** or **Search by ID (e.g. ~D1234 or ~F1234)**.
4. Click **Search**, or press Enter.

Typing or changing the mode does not run a search. Only **Search** or Enter does.

**Search** stays off until the box holds something the mode can search. Point at it to see why: **Type something to search for**, or, in **By ID#** mode, **An ID search takes ~D or ~F and the number, like ~D1234 or ~F1234**.

### Search by ID

In **By ID#** mode, type **~D** and the number to find a document (for example **~D1234**), or **~F** and the number to find a folder (**~F1234**). Upper or lower case both work. Nothing else goes in the box.

Searches **By content** and **By name** find documents only, not folders. An ID search is the one quick search that can find a folder.

## The results

<!-- screenshot: quick-search-results | Search results for a By content quick search: the heading with the quoted words, the Document contents and All libraries labels, Sorted by relevance, and a page of results -->

The results replace the folder's contents. Above them you see:

- **Search results for "…"**, with the words you searched for.
- What the words were matched against: **Document contents**, **Document name** or **Document ID**.
- **All libraries**, as a reminder that the search covered every library you can see.
- **Sorted by relevance**, when the server returned the results ranked by how well they match. Otherwise the newest changes come first. Click a column heading to sort by that column.

Long results are split into pages, with the same page controls as a folder's contents. You can change how many rows a page shows.

To go back to the folder you were in, click the back arrow (**Back to library**) or **Close search** (the **×** in the search box).

!!! note "You only find what you may see"
    Results only include documents you have permission to see. If you expect a document to exist and it does not appear, ask its owner to share it with you.

## When nothing matches

infoRouter shows **No documents matched.** with what was searched:

- **You searched for**: your words.
- **Where**: **Every library you can see**.
- **Matched against**: **The text inside documents** or **Document names**.
- **Included**: **Documents only, not folders**.

Under **Try**, it offers the next step. Click one to run it:

- **Search document names instead of their text** (after a search by content). A document's text can only be found once it has been indexed; its name may match where its text does not.
- **Look inside document text, not just names** (after a search by name).
- **Include folders — this searched documents only**: runs the same search again, folders included.
- **Build a more specific search**: opens [Advanced search](advanced-search.md).

After an ID search that finds nothing, the heading is **Nothing has that ID, or nothing you can see does.** It offers **Search document names for these characters instead** and **Build a more specific search**.

If the search itself fails, infoRouter shows **Couldn't search** with the server's reason, and offers to run it again.

## Save a quick search

If you are a search administrator (a member of the **[Search & Category Administrators]** group, or an administrator), the results heading has **Save this search**. It keeps the search as a [saved search or a search screen](saved-searches.md), so you can run it again later. It is offered even when the search found nothing.

## Search from other pages

The search box is also on your personal views and on **Tasks**. It still searches the library, not the list on screen: running the search takes you to the library and shows the results there. On **Tasks** the box starts folded away; click **Search library** to open it.

On a phone, tap the magnifier in the top bar. The box has the same modes, named **Content**, **Name** and **ID#**; tap the mode to change it. See [Searching](overview.md#on-a-phone).

## See also

- [Searching](overview.md)
- [Advanced search](advanced-search.md)
- [Search operators](search-operators.md)
- [Ignored keywords](ignored-keywords.md)
- [Saved searches](saved-searches.md)
