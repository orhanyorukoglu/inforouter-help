---
v9_status: reviewed
help_id: get-started.the-document-library
---

# The Document Library screen

The Document Library is where you work with libraries, folders and documents. The screen has a top bar and, below it, up to three panes side by side:

- the **rail** on the left, with your own views (**My work**) and the library tree (**Libraries**);
- the **list** in the middle, with the contents of the folder you opened;
- the **viewer pane** on the right, which shows a document or the properties of a document or folder when you open one.

<!-- screenshot: document-library-layout | Document Library at 1440×900 with a folder open: rail with My work and an expanded library on the left, the folder's documents in the list, and a PDF shown in the viewer pane on the right -->

## The top bar

The infoRouter logo on the left takes you to your **Home** page. Beside it, the name of your organization (**The document library of** …) opens **About infoRouter**.

The icons on the right:

| Icon | What it does |
|---|---|
| **Home** | Your Home page. See [Home](../my-work/home.md). |
| **Document Library** | Back to the library, to the folder you were in. |
| **Portals** | Opens Portals in its own window. Only when your installation includes Portals. |
| **Control Panel** | Opens the Control Panel in its own window. |
| **Tasks** | Your tasks. Greyed out, with the reason in its tooltip, when tasks are not licensed on your installation. See [Tasks](../tasks/overview.md). |
| **Clipboard** | Opens the clipboard. The badge shows how many items are on it. See [The clipboard](../library/clipboard.md). |
| **My Recycle Bin** | The items you deleted. See [Recycle bin](../my-work/recycle-bin.md). |
| **My download queue** | Documents you queued for download. See [Downloading documents](../documents/downloading.md). |
| **Activity** | Reports on work running in the background, such as enhancements. It shows how many entries are new. |

Tooltips show the keyboard shortcut where an icon has one.

Your name and initials, at the far right, open your menu (in a narrow window, only your initials are shown):

- **My profile**: see [Profile and settings](../my-work/profile-and-settings.md).
- **Settings**: shown only when your installation offers it.
- **Help**: opens the help for the screen you are on.
- **Feedback**: see [Sending feedback](sending-feedback.md).
- **About infoRouter**: the version of infoRouter and of the server.
- **Dark theme**: switches between light and dark. It is remembered in this browser.
- **Keyboard shortcuts**: see [Keyboard shortcuts](keyboard-shortcuts.md).
- **Sign out**.

!!! note "Guests"
    If you use infoRouter as a guest, without signing in, the top bar has only **Home**, and the menu has no **My profile** or **Settings**.

## The search bar

The search bar sits above the panes. It searches every library you can see, not just the folder that is open. Its placeholder says what it searches: **Search by document contents**, **Search by document name**, or **Search by ID (e.g. ~D1234 or ~F1234)**. See [Quick search](../search/quick-search.md).

## The rail

### My work

The **My work** block at the top of the rail leads to your own views. It is not shown to guests.

| Row | When it is shown |
|---|---|
| **Documents** | Always. The documents you own, with their number. See [My documents](../my-work/my-documents.md). |
| **Checked out** | When you have documents checked out, with their number. See [Checked-out documents](../my-work/checked-out.md). |
| **Pending tasks** | When tasks are waiting for you, with their number. Greyed out when tasks are not licensed. |
| **Subscriptions** | When you subscribe to documents or folders. See [Subscriptions](../notifications/subscriptions.md). |
| **Favorites** | Always. See [Favorites](../my-work/favorites.md). |
| **Recent** | Always. See [Recent documents](../my-work/recent.md). |

Click the arrow beside **My work** (**Hide my views** / **Show my views**) to fold the block. Folded, it still shows the number of checked-out documents and pending tasks added together, so nothing waiting for you is hidden.

### Libraries

Below **My work** is the library tree, headed **Libraries**. It lists every library you can use; see [Libraries](../library/libraries.md).

- Click a library or folder to open it in the list. It also expands to show its subfolders.
- Click the arrow in front of a folder to expand or collapse it without opening it.
- Archive libraries and public libraries have a folder icon in a colour of their own.

With the keyboard: **↑** and **↓** move between folders, **Home** and **End** go to the first and last, **→** expands a folder and **←** collapses it, and **Enter** or **Space** opens it.

If the libraries cannot be loaded, the tree says **Libraries could not be loaded.**, with the server's reason and a **Retry** button. If you are not a member of any library, it says **No libraries are available to you.** Ask your administrator to add you to one.

### Hiding and resizing the rail

- **Hide the library tree** (top right of the rail) folds the rail to a narrow strip. **Show the library tree** brings it back.
- Drag the rail's right edge to make it wider or narrower. You can also focus the edge and use the arrow keys.
- The rail folds by itself when you open the viewer pane, and comes back when you close it. In a window narrower than about 900 pixels it starts folded.

The **Send feedback** button sits at the foot of the rail.

## The list

When no folder is open, the list shows the infoRouter mark and version. On your first visit it also greets you with a short explanation of libraries, folders and checking out.

When a folder is open:

- **The folder path** runs along the top. Click any folder in it to go there, or **Libraries** to close the folder. **Alt+↑** goes up one folder.
- **The toolbar** has the **New**, **Edit**, **Tools** and **Advanced** menus. What they do is described on the pages for each task, such as [Uploading documents](../documents/uploading.md) and [Folders](../library/folders.md). Items you may not use are greyed out, with the reason.
- The refresh button (the circular arrows) reloads everything on screen from the server.
- **Show filters** opens a row of filters for the folder: **Containing text**, **Named**, **Search for:**, **Document type:** and **Format:**. While filters are on, the toolbar says how many (for example **1 filter active**); **Clear filters** removes them all.

### Rows

Each folder and document is one row. In front of the name are a checkbox and an arrow; at the end, a ☰ button.

- **Click a name** to open it. A folder opens in the list. A document opens in the viewer pane when infoRouter can show its format; other documents are downloaded. A web link opens its address in a new browser tab.
- **Click the arrow** (**Expand details for** …) to open the row's details below it, in cards such as versions and abstract.
- **Click the ☰ button** (**Actions for** …) for everything you can do with that item.
- **Select** rows with their checkboxes. **Ctrl**-click (**⌘**-click on a Mac) adds or removes a row, and **Shift**-click selects a range. The toolbar menus then act on the selection.
- While the viewer pane is open, clicking anywhere else on a row shows that item in the pane.

To choose and arrange columns, see [Views and columns](../library/views-and-columns.md).

### The footer

The bar under the list:

- **List view**, **Thumbnail view** and **Review view** switch how the folder is shown. **Review view** is offered only when you are signed in. See [Review view](../library/review-view.md).
- **Rows:** (**Tiles:** in the thumbnail view) sets how many items a page shows: 10, 20, 50 or 100.
- **Showing 1–20 of 135 items** tells you where you are.
- When there is more than one page: **First page**, **Previous**, **Page 1 of 7**, **Next** and **Last page**.

## The viewer pane

The viewer pane opens on the right when you open a document or the properties of a document or folder. Its title says what it shows: **Viewer**, **Document properties**, **Folder properties** or **Task**. In **Document properties**, a document you have not read yet is marked **New**, and one that changed since you last read it **Updated**.

The buttons in its header:

| Button | What it does |
|---|---|
| **View document** | Switches from the properties to the document itself. |
| **View properties** | Switches from the document to its properties. See [The properties panel](../metadata/properties-panel.md). |
| **Open task** | Back to the task the document was opened from. Only when you came from a task. |
| **Collapse** | Folds the pane to a narrow strip, to give the list the full width. **Show viewer** opens it again. |
| **Close** | Closes the pane. **Esc** does the same. |

Drag the pane's left edge to make it wider or narrower. On a narrow screen the pane covers the list instead of sitting beside it.

If you have unsaved changes in the pane, infoRouter asks before closing it.

See [Viewing documents](../documents/viewing.md).

## See also

- [Basic concepts](concepts.md)
- [Signing in](signing-in.md)
- [Using infoRouter on a phone](using-a-phone.md)
- [Keyboard shortcuts](keyboard-shortcuts.md)
