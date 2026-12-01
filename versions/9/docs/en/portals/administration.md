---
v9_status: reviewed
help_id: portals.administration
---

# Portal administration

Portal administration is creating portals and designing what is on them: the cards, their layout and the images they use. All of it is done in Portals.

## Who can administer portals

You must be signed in as the built-in **SYSADMIN** account. Everyone else is an ordinary portal user. There is no separate portal administrator role to assign.

It does not matter where you signed in: SYSADMIN arriving from the Document Library or the Control Panel can administer portals too.

Anyone else who opens an administration page sees **Access denied**: "You need administrator privileges to access this page."

## Open Portal Management

1. Open your account menu at the right of the top bar.
2. Choose **Portal admin**.

The **Portal Management** page lists every portal.

<!-- screenshot: portals-management | Portal Management page with several portals listed, the Default portal marked with a star, one row's actions menu open -->

| Column | What it means |
|---|---|
| **Name** | The portal's name. A star marks the default portal. |
| **Description** | The portal's description, or **—**. |
| **Type** | **Default** for the default portal, **Custom** for the others. |
| **Updated** | When the portal was last changed. |
| **Actions** | The ☰ menu of what you can do with the portal. |

The buttons at the top:

- The refresh button (the circular arrows) reloads the list.
- **View default portal** opens the default portal.
- **Legacy Portals** opens the **Legacy Portal Browser** (see [Import a legacy portal](#import-a-legacy-portal)).
- **Create portal** creates a new one.

The default portal is the one people see before they sign in. See [Portals overview](overview.md) and [Portal users](users.md).

## Create a portal

1. On **Portal Management**, click **Create portal**.
2. Under **Choose a template**, pick a starting layout. The templates are **Blank** (picked unless you choose another), **Welcome**, **Dashboard**, **Bento** and **Sidebar**.
3. Enter a **Portal name**.
4. Optionally enter a **Description**.
5. Click **Create portal**.

The new portal opens in edit mode, ready to design.

## Manage a portal

Open the ☰ menu on the portal's row:

| Action | What it does |
|---|---|
| **View** | Opens the portal. |
| **Edit** | Changes the **Portal name** and **Description**. Click **Save changes**. |
| **Design** | Opens the portal in edit mode. See [Design a portal](#design-a-portal). |
| **Duplicate** | Makes a copy with all its cards and settings. Enter a **New portal name** (it starts as "Copy of" and the name) and click **Duplicate**. The copy opens in edit mode. |
| **Delete** | Deletes the portal. |

### Delete a portal

1. Open the portal's ☰ menu and choose **Delete**.
2. Confirm with **Delete portal**.

!!! warning "This cannot be undone"
    The portal and all its cards are deleted permanently.

The default portal cannot be deleted (**Delete (not the default portal)**), and neither can a portal infoRouter created itself (**Delete (not a system portal)**).

## Design a portal

To change a portal's cards and layout, put it in edit mode. Either:

- choose **Design** from its menu on **Portal Management**, or
- open the portal and click the round pencil button at the bottom right (**Edit portal**), or press **Ctrl+E**.

Edit mode needs a tablet or desktop screen. On a phone, infoRouter says **Edit mode requires a larger screen**.

In edit mode, a toolbar appears at the bottom of the page:

<!-- screenshot: portals-edit-toolbar | A portal in edit mode: cards with grip handles and gear buttons in their headers, the editing toolbar at the bottom centre -->

| Button | What it does |
|---|---|
| **Add card** | Adds a card to the portal. |
| **Portal settings** | The portal's name, header and grid. |
| **Resources** | Uploads and manages the portal's images. |
| **Undo** (**Ctrl+Z**) | Takes back the last change. |
| **Redo** (**Ctrl+Y** or **Ctrl+Shift+Z**) | Puts it back again. |
| **Preview** | Turns off the editing buttons so you can look the portal over. Click **Exit preview** to carry on editing. |
| **Discard** | Leaves edit mode and throws away unsaved changes. If there are any, confirm with **Discard changes**, or click **Keep editing**. |
| **Save** (**Ctrl+S**) | Saves your changes and leaves edit mode. |

!!! note "Nothing is kept until you click Save"
    The settings panels apply changes to the portal on screen only. Click **Save** in the toolbar to keep them. If you try to leave the portal with unsaved changes, infoRouter asks first (**Leave without saving?**).

While there are unsaved changes, **Ctrl+E** does not leave edit mode: it warns **You have unsaved changes**.

### Add a card

1. Click **Add card**.
2. Pick a category: **Static content**, **Document cards**, **Interactive cards**, **Stats** or **Extensibility**.
3. Click the card you want.

The card is added at the bottom of the portal and its **Card settings** open.

| Category | Cards |
|---|---|
| **Static content** | **Static text**, **Image**, **Link farm**, **Search**, **Welcome** |
| **Document cards** | **Folder content**, **Document content**, **Recent documents**, **Favorites**, **My documents**, **Checked out**, **Subscriptions** |
| **Interactive cards** | **Tasks**, **Document upload**, **Document template** |
| **Stats** | **Favorite stats**, **My documents stats**, **Subscriptions stats**, **Checked out stats**, **Tasks stats**, **View log stats**, **Membership**, **Roles**, **Due tasks** |
| **Extensibility** | **Custom API**, **Iframe**, **Weather** |

Some limits:

- A portal has one search bar. A **Search** card is shown as the search bar above all the other cards, not in the grid. Once a portal has one, the card says **This portal already has its search bar**.
- The default portal is shown to people who are not signed in, so it takes only **Static content** and **Extensibility** cards.

### Move and resize cards

- **Move**: drag the card by its header (the grip at its left).
- **Resize**: drag the card's lower-right corner.

You can also set the position with numbers on the **Position** tab of the card's settings.

### Change a card's settings

Click the gear in the card's header (**Settings for** and the card's title). If the header is hidden, the gear sits at the card's top right.

The **Card settings** panel has these tabs. Each has its own **Apply** button.

**Content.** What the card shows. Offered for **Static text**, **Image**, **Link farm**, **Search**, **Iframe**, **Custom API**, **Weather** and **Welcome**.

**General.**

- **Title**: the card's title.
- **Anonymous Access**: show this card to people who are not signed in. Not offered on the default portal (every card there is shown to them) or for **Stats** cards.
- **Show header**: show the card's title bar.

**Style.**

- **Header colors**: **Background** and **Text**. If the two are hard to read together, infoRouter shows the text in black or white instead.
- **Border & shadow**: **Show border**, **Show shadow**, and the border's **Color** and **Radius**.

**Position.**

| Field | What it sets |
|---|---|
| **Width (columns)** | From 2 up to the number of grid columns. |
| **Height (rows)** | 1 to 12 rows. |
| **Column** | 1 is the left edge. |
| **Row** | 1 is the top. Cards below move down to make room. |

### Delete a card

1. Open the card's settings.
2. Click **Delete card** and confirm with **Delete card**.

**Undo** brings the card back until you save.

### Portal settings

Click **Portal settings** in the toolbar. Each tab has its own **Apply** button.

**General.**

- **Portal name**. The default portal cannot be renamed.
- **Description**.
- **Switching to other apps**: **Allow Document Library access** and **Allow Control Panel access**. When off, that app's icon is not in this portal's top bar. These apply to signed-in users only: a visitor who has not signed in never sees either icon.

**Header.**

- **Portal title**: shown in the top bar.

**Grid.**

| Field | Range | Default |
|---|---|---|
| **Grid columns** | 6 to 24 | 12 |
| **Grid gap (px)**: space between cards | 0 to 48 | 16 |
| **Grid padding (px)**: padding around the grid's edge | 0 to 64 | 24 |

A **Preview** shows the result.

### Images (resources)

Images for **Image** cards and other content are uploaded per portal. Click **Resources** in the toolbar to open the **Resource manager**.

- **Upload**: drag an image onto the panel, or click **Browse files**. The panel accepts JPG, PNG, GIF, WebP and SVG, up to 10 MB. The upload happens straight away; it does not wait for **Save**.
- **Copy a link**: point at an image and click the copy button (**Copy link to** and the file name).
- **Delete**: point at an image, click the delete button, and confirm with **Delete resource**.

!!! warning "Deleting an image is permanent"
    Cards that show the image will show nothing.

## Import a legacy portal

Portals made in the classic infoRouter interface can be brought into the new Portals.

1. On **Portal Management**, click **Legacy Portals**.
2. In the **Legacy Portal Browser**, click a portal.
3. Check what will convert. The page shows the portal's **Version**, **Total Gadgets**, **Personalization** and **Logo**, a **Conversion summary**, and a table mapping each **Legacy gadget** to its **New card type**:
    - **Matched**: converts to a card that does the same job.
    - **Approximate**: converts to the nearest card; the note says what differs.
    - **Unsupported**: has no matching card and is skipped.
    - **Hidden**: hidden gadgets are not brought across.
4. Click **Import as new portal**.
5. Enter a **Portal name** and click **Import portal**.

The new portal opens in edit mode. The legacy portal itself is not changed.

## See also

- [Portals overview](overview.md)
- [Portal users](users.md)
- [Control Panel](../admin/overview.md)
