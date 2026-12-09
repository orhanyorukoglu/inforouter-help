---
v9_status: reviewed
help_id: library.clipboard
---

# The clipboard

The clipboard is a list you build up as you work. Add documents and folders to it from different folders, libraries or search results, then act on all of them at once: copy or move them to one place, download them, delete them, and more.

The clipboard is kept in this browser, for you only. It stays when you close the tab, restart the browser or sign out, until you empty it with **Clear all**. Another person signing in on the same browser sees their own clipboard, not yours. It is not available on a phone or to guests.

<!-- screenshot: clipboard-drawer | the Clipboard panel open on the right, holding three documents and one folder from different folders, Clipboard actions expanded -->

## Add items to the clipboard

Select one or more documents or folders, then do one of these:

- Click **Add to clipboard** in the bar that appears above the list when items are selected.
- Choose **Edit › Add to clipboard** (++shift+b++).
- In a row's ☰ menu, choose **Add to › Clipboard**.
- While viewing a document, click the **Add to clipboard** button at the top of the viewer.

An item already on the clipboard is not added twice; infoRouter tells you when some or all of them were already there.

## Open the clipboard

Click the **Clipboard** button in the top bar, or press ++shift+c++. The button shows how many items the clipboard holds. Press the same key, click **Close clipboard** or press ++esc++ to close it.

Each item shows its name and the folder it is in. Click **Remove from clipboard** (the ×) beside an item to take it off the list. This only removes it from the clipboard; the item itself is not changed.

## Choose what to act on

The actions apply to the items you tick. Tick the boxes beside items to choose them; **Select all** ticks every item, and **Clear selection** unticks them. With nothing ticked (**none selected**), every action except **Clear all** is unavailable.

## Clipboard actions

Click **Clipboard actions** at the bottom of the panel to show the actions. It shows how many ticked items they will apply to. When you open a clipboard that holds items, the actions slide halfway open and back down, and the bar lights up, to show where they are. On an empty clipboard, or with no items ticked, the actions are shown but unavailable.

| Action | What it does |
|---|---|
| **Copy here** and **Move here** | Copy or move the items to the folder open in the library. The folder's path is shown on the button. Only offered while a folder is open, not during a search or in Tasks. If you can't add the items there, the buttons are unavailable and say why. |
| **Copy to…** and **Move to…** | Choose a destination folder in the **Copy** or **Move** window, then click **Copy here** or **Move here**. You can create a new folder on the way. |
| **Download** | Downloads the documents: one as itself, several as a .zip file. Folders are skipped. |
| **Favorites** | Adds the items to your favorites. |
| **Download queue** | Adds the items to your download queue. |
| **Subscribe** | Subscribes you to the items, so you are notified of changes. |
| **Create task** | Opens a new task for the documents on the clipboard. Folders are left out. Needs the Workflow module. |
| **Properties** | Opens the properties of a document. Tick exactly one document first. |
| **Go there** | Opens the item's place in the library: a folder opens itself, a document opens the folder it is in. Tick exactly one item first. |
| **Delete** | Deletes the items from infoRouter. Confirm with **Delete** in **Delete items**. |
| **Clear all** | Empties the clipboard, whatever is ticked. The items stay in infoRouter. With more than three items, confirm with **Clear** in **Clear clipboard**. |

!!! warning "Delete is not Clear all"
    **Delete** removes the items from infoRouter itself and cannot be undone. To empty the clipboard only, use **Clear all**.

The panel closes when an action starts, and infoRouter reports the result when it finishes. Items that were moved or deleted leave the clipboard; items that were copied stay on it. If some items could not be handled, infoRouter lists them with the reason.

Moving checks the same rules as anywhere else: a document that is cut off can't be moved, and a folder may need permission to leave its library.

## Paste from clipboard is something else

**New › Paste from clipboard** (++ctrl+v++, ++cmd+v++ on a Mac) uses your computer's clipboard, not this one: it uploads a file, screenshot or text you copied on your computer. See [Uploading documents](../documents/uploading.md#paste).

## See also

- [Copying and moving](../documents/copy-and-move.md)
- [Deleting](../documents/deleting.md)
- [Downloading](../documents/downloading.md)
- [Favorites](../my-work/favorites.md)
- [Subscriptions](../my-work/subscriptions.md)
- [Creating tasks](../tasks/creating.md)
- [The properties panel](../metadata/properties-panel.md)
