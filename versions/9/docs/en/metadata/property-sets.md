---
v9_status: reviewed
help_id: metadata.property-sets
---

# Custom property sets

A custom property set is a group of fields your administrator defines, such as the invoice number, amount and customer of an invoice. You fill them in on a document or a folder. The values make items easy to find later, for example every invoice over a certain amount.

Administrators create and change the sets in the Control Panel (see [Property sets](../admin/property-sets.md)). For ideas on what sets to use, see [Property set examples](property-set-examples.md).

## See an item's custom properties

**On a document.** Open its properties (see [The properties panel](properties-panel.md)). On the **General** tab, open the **Custom properties** card.

**On a folder.** Open the folder's properties (see [Folder properties](../library/folder-properties.md)). On the **General** tab, open the **Custom properties** card.

The card lists each set on the item under **Custom property set -** followed by the set's name, with its fields and their values. A field with no value shows **—**. The line under the values says who applied the set and when, for example **Applied by** a name **on** a date. If the item has no sets, the card says **No custom properties**.

A set can be on an item more than once. Each one is a separate row.

<!-- screenshot: property-sets-card | Document properties pane, General tab, Custom properties card expanded with one set showing its fields, values and the Edit and Delete buttons -->

**In the list.** Expand a document's row. If the document has custom properties, a card named for the count appears, for example **1 property set** or **2 property sets**. Open it to read the values under **Property sets**. You can't change them there: use the **Custom properties** card.

## Add a property set

1. In the **Custom properties** card, click **Add**.
2. In the **Add custom property set** window, choose a set from **Property set**.
3. Fill in the fields that appear.
4. Click **Add property set**.

The list offers only the sets meant for the kind of item you are on, documents or folders. A set your administrator limited to certain libraries appears only in those libraries.

Fill in at least one field. Fields marked with a red **\*** are required: infoRouter names any that are empty and does not save until you fill them in. If the server refuses the set, its reason appears in the window, which stays open.

<!-- screenshot: property-sets-add | Add custom property set window with a set chosen and its fields shown, one field marked required -->

## Filling in the fields

Each field looks the way your administrator set it up:

| Field | How you fill it in |
|---|---|
| Text | Type the value. Some text fields take only a set number of characters. |
| Number | Type a number. |
| Date | Pick a date. |
| Yes or no | Choose **True**, **False** or **Not set**. |
| Check box | Tick it for yes, clear it for no. |
| Drop-down list or list box | Choose a value, or **Not set**. |
| Radio buttons | Choose one. **Not set** is offered when the field is not required. |
| Lookup | Click **Choose…**. A window lists the lookup's rows with all their columns. Type in the search box to narrow them, click a row, then click **Use** (or double-click the row). Click **×** beside the field to clear it. |

A lookup row can fill more than its own field. Each column named after another field of the set fills that field too, and clearing the lookup empties them. The window says which fields a row fills, and their columns carry the fields' names. A row that can't be used is greyed. Point at it to see why, for example when a value is too long for the field it fills.

If a lookup's list has not been set up yet, the field is a text box and says **Its list of values has not been set up, so it is typed in.** If the list can't be read, the field is also a text box. It gives the reason, followed by **It is typed in.**

When you edit a set, a value that is no longer in the field's list stays as one of the choices, so you don't lose it by accident.

## Edit a property set

1. In the **Custom properties** card, click **Edit** on the set.
2. Change the values in the window, which is named **Edit** followed by the set's name.
3. Click **Save property set**.

Required fields are checked as when you add a set. If the save is refused, the server's reason appears in the window.

Each row keeps its number, also after an earlier row is deleted. If the server sends a row without its number, the card shows **The server sent no row number, so it can't be changed here.** in place of **Edit** and **Delete**.

## Delete a property set

1. In the **Custom properties** card, click **Delete** on the set.
2. infoRouter asks **Delete custom property set?** and names the row and the set.
3. Click **Delete**.

!!! warning "This cannot be undone"
    Deleting removes that row of values from the item.

## Values filled in by infoRouter Connect

infoRouter Connect can read a document and fill in its custom properties for you (see [infoRouter Connect](../integrations/inforouter-connect.md)). Those rows need a person to check them:

- The set shows **Awaiting review** until someone saves it, then **Reviewed**.
- Beside it, a label shows how sure Connect was, for example **High confidence (93%)**. The levels are **Poor** (below 70%), **Low** (70% to 79%), **Medium** (80% to 89%) and **High** (90% and above).
- The card says how many rows nobody has checked yet.
- The line under the values reads **Extracted by** or **Reviewed by**, with the date.

To review a row, check its values, then:

- click **Approve** if they are right. The row is saved as it is and marked **Reviewed**.
- click **Edit** to correct them, then **Save property set**. Saving is the review.

In the documents list, the document's status reads **Needs review**. Click it to go straight to the **Custom properties** card.

## When you can't change them

The **Add**, **Edit**, **Delete** and **Approve** buttons are not shown:

- when you are signed in as a guest, and
- on a folder that has a cutoff date (see [Cutoff](../records/cutoff.md)).

Otherwise the server checks your rights when you save, and shows its reason if it refuses.

## See also

- [The properties panel](properties-panel.md)
- [Document types and tags](document-types-and-tags.md)
- [Property set examples](property-set-examples.md)
- [Advanced search](../search/advanced-search.md)
