---
v9_status: reviewed
help_id: search.search-screens
---

# Search screens

A search screen is a shorter version of the **Advanced search** form. It shows only the fields someone chose, and some of them may already be filled in. Readers fill in the rest and click **Search**.

A search screen can also carry fixed filters: values in fields the screen does not show. They apply to every search run from the screen, and the reader cannot change them. For example, a screen for contracts can show only **Containing text** and **Search by date**, and always search one folder.

In earlier versions of infoRouter, search screens and shared saved searches were managed by **Category Administrators**. In version 9 these are the search administrators.

## Use a search screen

1. Open **Advanced search** (see [Advanced search](advanced-search.md)).
2. In the **Search screens** list on the left (above the form in a narrow window), click the screen you want. **Advanced Search**, at the top, is the full form. The screens follow in alphabetical order.
3. Fill in or change the fields on the screen.
4. Click **Search**.

**Reset** empties the form and goes back to **Advanced Search**.

If part of a screen can no longer be used, infoRouter says which part (**This search page cannot be used in full: …**) and puts the rest on the form.

<!-- screenshot: search-screen-in-use | The Advanced search page with a search screen selected in the Search screens list, showing only its few fields -->

## Who can create search screens

Search screens are shared with everyone they are made for, so only search administrators can create, edit and delete them: members of the **[Search & Category Administrators]** group, and administrators. An administrator adds people to the group in the Control Panel (see [Groups](../admin/groups.md)).

For everyone else, the **Search screens** list has no **New search screen** button and no row menus.

## Create a search screen

There are two ways to start:

- Click **+** (**New search screen**) at the top of the **Search screens** list. The **New search screen** window opens.
- Or fill in the form, click **Save this search**, and under **Keep it as** choose **Search screen**.

In both cases, the values on the form go into the new screen. Fill in the form first with any values you want the screen to start with or to fix.

Then:

1. Enter a **Name**, at least 5 and at most 64 characters.
2. Enter a **Description**, up to 255 characters. It is required.
3. Under **Who can run it**, choose **Everyone who signs in**, and **Anonymous visitors as well** if anonymous visitors should have it too.
4. To limit it to some groups, click **Choose…** under **Restrict to groups (optional)** and pick them. With no group chosen, it says **No group restriction**.
5. Under **Fields on the screen**, tick the fields readers fill in. The fields are grouped as on the form: **Query**, **Where to look**, **Identity & attributes**, **Ownership & metadata** and **Status & lifecycle**. At least one field must be ticked.
6. Click **Create**.

### Fields with a value

A field you filled in on the form shows its value under its name in **Fields on the screen**:

| You... | It shows | What it means |
|---|---|---|
| Tick the field | **Starts as** and the value | Readers see the field with this value in it, and can change it. |
| Leave the field unticked | **Always** and the value | A fixed filter. Readers do not see the field, and every search from the screen uses this value. |

<!-- screenshot: new-search-screen | The New search screen window with a name, description, Who can run it, and Fields on the screen with some fields ticked, one showing "Starts as" and one showing "Always" -->

## Edit a search screen

1. In the **Search screens** list, point at the screen and click its menu (☰), then **Edit**.
2. The screen opens on the form, marked **Editing** and its name. While you edit, the form shows every field, including those the screen hides, so you can change fixed filters too.
3. Change the values. You can click **Search** to try them.
4. Click **Save changes…**.
5. In **Edit search screen**, change the **Name**, **Description**, **Who can run it**, **Restrict to groups (optional)** or **Fields on the screen** if needed.
6. Click **Save changes**. The screen opens again as readers will see it.

## Delete a search screen

1. In the **Search screens** list, point at the screen and click its menu (☰), then **Delete**.
2. Confirm with **Delete**.

!!! warning "This cannot be undone"
    The search screen is removed for everyone who uses it.

## See also

- [Advanced search](advanced-search.md)
- [Saved searches](saved-searches.md)
- [Searching](overview.md)
