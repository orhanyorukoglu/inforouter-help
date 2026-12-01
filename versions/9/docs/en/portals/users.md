---
v9_status: reviewed
help_id: portals.users
---

# Portal users

This page explains which portal a person sees and which cards on it, and what a portal administrator controls about that. Creating and designing portals is described in [Portal administration](administration.md).

## Who is a portal user

Everyone who opens Portals is a portal user:

- **Visitors who have not signed in.** The account menu says **Guest**.
- **Signed-in users.** Any infoRouter account.

Only the built-in **SYSADMIN** account can administer portals. There is no portal administrator role to give to other users. See [Who can administer portals](administration.md#who-can-administer-portals).

## Portals are not assigned to users

In infoRouter version 9 you do not assign portals to users or user groups. There is no list of portal users to add people to or remove them from. Every signed-in user can open every portal.

Which portal a person sees depends only on whether they are signed in:

| Who | Portal they see |
|---|---|
| Visitor who has not signed in | The default portal. If they open another portal by its address, they are taken back to the default portal. |
| User who signs in on the Portals sign-in page | A portal other than the default one. If there is no other portal, the default portal. |
| User who arrives from the Document Library or the Control Panel | The default portal. |
| User whose session ends, or who signs out | The default portal. |

A signed-in user can open any portal by its address. The address ends in the portal's name, for example `#/Sales`.

The infoRouter logo at the left of the top bar (**Home**) always goes to the default portal.

## What a user sees on a portal

A portal administrator decides, card by card, what visitors who have not signed in can see:

- **Anonymous Access** on the card's **General** tab shows the card to visitors who have not signed in.
- A card without **Anonymous Access** is shown only to signed-in users.

Signed-in users see every card on the portal. There is no setting that shows a card to some signed-in users and not to others. Cards such as **My documents**, **Tasks** or the **Stats** cards show each user their own work in infoRouter, so two users see different content in the same card.

On the default portal every card is shown to visitors, so **Anonymous Access** is not offered there. See [Change a card's settings](administration.md#change-a-cards-settings).

## Which apps a user can switch to

Each portal decides whether its top bar shows the **Document Library** and **Control Panel** icons: **Allow Document Library access** and **Allow Control Panel access** on the **General** tab of **Portal settings**. These apply to signed-in users. Visitors who have not signed in never see either icon. See [Portal settings](administration.md#portal-settings).

Turning an icon off only removes it from the portal's top bar. It does not stop the user opening the Document Library or the Control Panel some other way.

## See also

- [Portals overview](overview.md)
- [Portal administration](administration.md)
- [Signing in](../get-started/signing-in.md)
- [Control Panel](../admin/overview.md)
