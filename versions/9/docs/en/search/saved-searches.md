---
v9_status: reviewed
help_id: search.saved-searches
---

# Saved searches

A saved search runs a search that someone kept, with one click and nothing to fill in. Each one runs exactly the search it was saved as, so its results change as documents are added, changed or removed.

In earlier versions of infoRouter these were called **Categories**. They are now saved searches.

## Run a saved search

1. Open the search box's menu (**Choose what to search**) and choose **Saved searches**. On a phone, tap the **Saved searches** button beside the search box.
2. Click the saved search you want. Its name and description are on the row.

The results appear in the list, as for any search. If a saved search holds a criterion that can no longer be run, infoRouter runs the rest and tells you which part it left out.

To leave the list without running anything, click **Back to Document Library**.

<!-- screenshot: saved-searches-list | The Saved searches screen with a few rows under Shared and Yours, the row menu open on one -->

### Shared and Yours

When there are both kinds, the list is split under two headings:

- **Shared**: saved searches published for the whole installation.
- **Yours**: your personal saved searches.

When there is only one kind, the list has no headings.

## Who can create saved searches

Saved searches are published for everyone, so only search administrators can create them: members of the **[Search & Category Administrators]** group, and administrators. If you are not one, the **Save this search** button does not appear. The group is managed in the Control Panel.

## Save a search

1. Run a search, from the search box or the **Advanced search** form.
2. Click **Save this search** above the results. It is also on the **Advanced search** form, once the form has at least one search term, and under the message when a search finds nothing.
3. Under **Keep it as**, choose:
    - **Saved search**: runs this exact search with one click. Nothing to fill in.
    - **Search screen**: a shorter form with only the fields you pick. The reader fills them in. See [Search screens](search-screens.md).
4. Enter a **Name**, at least 5 and at most 64 characters.
5. Enter a **Description**, up to 255 characters. It is required.
6. Under **Who can run it**, choose **Everyone who signs in**, and **Anonymous visitors as well** if anonymous visitors should have it too.
7. To limit it to some groups, click **Choose…** under **Restrict to groups (optional)** and pick them. With no group chosen, it says **No group restriction**.
8. Click **Create**.

**Save this search** is not offered for results that came from running a saved search.

<!-- screenshot: save-this-search | The Save this search window with Saved search selected, a name, description and Who can run it filled in -->

## Edit a saved search

You can edit shared saved searches if you are a search administrator, and your own personal ones.

1. Open **Saved searches**.
2. Point at the row and click its menu (☰), then **Edit**.
3. The **Advanced search** form opens with the saved search's criteria, marked **Editing** and its name. Change the criteria. You can click **Search** to try them first.
4. Click **Save changes…**.
5. In **Edit saved search**, change the **Name**, **Description**, **Who can run it** or **Restrict to groups (optional)** if needed. A personal saved search has only the name and description.
6. Click **Save changes**. You return to the **Saved searches** list.

The row menu is not shown on a phone.

## Delete a saved search

1. Open **Saved searches**.
2. Point at the row and click its menu (☰), then **Delete**.
3. Confirm with **Delete**.

!!! warning "This cannot be undone"
    The saved search is removed for everyone who can run it.

## See also

- [Search screens](search-screens.md)
- [Advanced search](advanced-search.md)
- [Searching](overview.md)
