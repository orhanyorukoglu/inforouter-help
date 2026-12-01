---
v9_status: reviewed
help_id: portals.overview
---

# Portals overview

Portals is the third infoRouter app, beside the Document Library and the Control Panel. A portal is a page of cards: text, images, links, a search bar, lists of documents, tasks, statistics and more. Portals give people a simple way in to infoRouter, with only the things they need on one page.

This page explains what portals are and what people see on them. To create and design portals, see [Portal administration](administration.md).

## The default portal and the other portals

There are two kinds of portal:

- **The default portal.** The one people see before they sign in. It cannot be deleted. Because it is shown to people who are not signed in, it holds only cards that need no account: static content such as text, images and links, and embedded content such as web pages and weather.
- **Other portals.** Shown to people who have signed in. They can hold any card, including cards with the user's own documents, tasks and statistics.

## Visiting without signing in

Opening Portals without signing in shows the default portal. The account menu at the right of the top bar says **Guest**.

A visitor who is not signed in:

- sees only the cards the portal shows to everyone,
- cannot open another portal by its address: they are taken back to the default portal,
- does not see the Document Library and Control Panel icons in the top bar.

To sign in, open the **Guest** menu and choose **Sign in**. The sign-in page has **Continue as guest** to go back to the default portal without signing in. See [Signing in](../get-started/signing-in.md).

## After signing in

When you sign in, infoRouter takes you to a portal other than the default one, and the address shows that portal's name. If there is no other portal, you stay on the default portal.

Signing in to the Document Library or the Control Panel signs you in to Portals too, in the same browser.

When you sign out, or your session ends, you go back to the default portal.

## What is on a portal

<!-- screenshot: portals-overview | A signed-in user's portal: the top bar with logo, portal title, app icons and account menu, the search bar, several cards (a document list, tasks, a stats card), and the footer -->

### The top bar

From left to right:

- **The infoRouter logo** (**Home**). Takes you to the default portal.
- **The portals of** and the name of your organization. Opens **About infoRouter**.
- **The portal's title**, in the middle.
- **Refresh all cards**. Reloads every card on the portal. Shown when you are signed in.
- **The app icons**: **Document Library**, **Portals** and **Control Panel**. They switch between the three apps without signing in again. A portal can hide the Document Library or Control Panel icon.
- **The account menu**, with your name. It has:
    - **Portal admin**: opens **Portal Management**. Only for portal administrators.
    - **Feedback**: opens the feedback form. See [Sending feedback](../get-started/sending-feedback.md).
    - **About infoRouter**.
    - **Dark theme**: switches between the light and dark theme. The choice is shared with the Document Library and the Control Panel.
    - **Sign out**, or **Sign in** if you are not signed in.

### The search bar

If the portal has a **Search** card, it is shown as a search bar across the top of the page, above all the other cards.

### Cards

The cards fill the rest of the page. What a card shows depends on its type. Some show content the portal administrator wrote, such as text, images and links. Others show your own work in infoRouter, such as **My documents**, **Favorites**, **Checked out** and **Tasks**, or let you act, such as **Document upload**.

A card that needs an account says so to someone who is not signed in, for example **Sign in to see your documents** or **Sign in to upload documents**.

Clicking a document in a card opens it. PDF files, images, plain text, audio and video open in a new browser tab. Other files are downloaded.

The card types and their settings are listed under [Add a card](administration.md#add-a-card).

### The footer

Under the cards: **The portals of** and your organization's name, a link to the **License agreement**, and **Powered by infoRouter**. The bug button at the left of the footer opens the feedback form.

## Who can change portals

Only portal administrators can create and design portals. In infoRouter version 9 that is the built-in **SYSADMIN** account. A portal administrator sees two things other users do not:

- **Portal admin** in the account menu, which opens **Portal Management**.
- The round pencil button at the bottom right of a portal (**Edit portal**, or **Ctrl+E**), which puts the portal in edit mode.

See [Portal administration](administration.md).

## See also

- [Portal administration](administration.md)
- [Portal users](users.md)
- [Signing in](../get-started/signing-in.md)
- [Control Panel](../admin/overview.md)
