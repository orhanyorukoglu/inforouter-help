---
v9_status: reviewed
help_id: integrations.custom-menus
---

# Custom menus

Your organization can add its own entries to the Document Library: links to in-house applications or third-party tools that work with your documents and folders. These entries are called custom menus. An administrator sets them up in the Control Panel, and they are the same for everyone.

If your organization has none, you won't see anything described on this page.

## Where to find them

Custom entries are collected in one menu, **Integrations**, at the end of the menu bar above the document list. They are kept apart from the Document Library's own menus, so you can tell which pages come from your organization.

Inside **Integrations**:

- Some entries may sit directly in the menu.
- Others are grouped in submenus, named as your administrator set them up.
- **Selected items** holds the entries that work on the documents and folders you select in the list.

If there is only one group, its entries appear directly under **Integrations**.

Hover over an entry to see its description, when your administrator added one.

<!-- screenshot: integrations-menu | Document list with the Integrations menu open, showing a direct entry, a submenu and Selected items -->

## Open a custom page

1. Open the folder you want to work in.
2. If the entry is under **Selected items**, select one or more documents or folders in the list first.
3. Open **Integrations** and click the entry.

The page opens in a new window or tab, or in the window your administrator chose for it.

infoRouter passes the page:

- the folder you are in,
- the documents and folders you selected,
- the address of the infoRouter web service, so the page can work with infoRouter,
- your sign-in, if your organization's licence allows it, so the page can act on your behalf with your permissions.

What the page then does depends on how your organization built it.

## When an entry is greyed out

Hover over it to see why:

- **Select a document or folder first.** Entries under **Selected items** need a selection.
- **Sign in to open this page.** Custom pages need a signed-in user.

Guests do not see the **Integrations** menu.

## See also

- [infoRouter integrations](overview.md)
