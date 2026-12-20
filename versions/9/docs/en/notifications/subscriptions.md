---
v9_status: reviewed
help_id: notifications.subscriptions
---

# Subscriptions

When you subscribe to a document or a folder, infoRouter notifies you when something happens to it. You choose which events reach you. You can also subscribe other people, or a whole group so that every member is notified.

For how notifications are delivered, see [Notifications](overview.md).

## Events you can be notified about

Each subscription has its own set of events. They are switched on and off on the item's **Subscribers** tab (see [Choose which events notify you](#choose-which-events-notify-you)).

Documents and folders both have these events:

**Read**, **Change**, **Update**, **Check out**, **Check in**, **Approve**, **Reject**, **Comment**, **Move**, **Delete**

A folder subscription has one more setting:

- **New documents**: be notified when a document is added to the folder.

Whether a folder subscription also covers the sub-folders is chosen when you subscribe from the **Subscribers** tab (see below).

A new subscription starts with every event switched on, including **New documents** for a folder.

## Subscribe to documents and folders

1. In the list, select one or more documents or folders.
2. Choose **Subscribe** from the **Edit** menu, or press **Shift+F**.
3. The **Subscribe** window says what will happen. If you selected folders, you can turn on **Include everything inside the selected folders**. This subscribes you to the sub-folders and the documents in them as they stand now. Anything added to them later is not picked up.
4. Click **Subscribe**.

infoRouter tells you how many items you were subscribed to. If some could not be subscribed, it says how many failed and why.

**Subscribe** is only offered when at least one selected item is one you are not yet subscribed to.

<!-- screenshot: subscribe-window | Subscribe window for two selected folders, with "Include everything inside the selected folders" visible -->

You can also subscribe from these places:

- **The Subscribers tab.** Open the document's or folder's properties, go to **Subscribers** and click **Subscribe me**. On a folder, tick **Subscribe me to the sub-folders too** first to cover the sub-folders that exist now.
- **An empty folder.** If a folder is empty and you can't add to it, the list offers **Subscribe**, so you hear when something is added. Once you are subscribed it says so instead.
- **The clipboard.** Click **Subscribe** to subscribe to the items on it.

## Choose which events notify you

1. Open the document's or folder's properties and go to the **Subscribers** tab.
2. Find your own name in the list. Its events are shown as small buttons; the ones that are on are highlighted.
3. Click an event to switch it on or off. The change is saved at once.
4. For a folder, tick or clear **New documents** under your events.

You can only change your own events. For other subscribers, the tab shows the events they have switched on, and for a folder whether they get **New documents**. Each row also shows how their e-mail arrives (format, language, document attached), and **Disabled account** marks a subscriber whose account is disabled.

The **Subscribers** tab is not shown to guests.

<!-- screenshot: subscribers-tab | Subscribers tab of a folder, with your own row (event buttons, New documents) and one group row -->

## Unsubscribe

1. In the list, select the documents or folders.
2. Choose **Unsubscribe** from the **Edit** menu, or press **Shift+F**.
3. If you selected folders, you can turn on **Include everything inside the selected folders**. This clears the same reach that subscribing with that option covered.
4. Click **Unsubscribe**.

Items you were not subscribed to are left as they are. A subscription you have through a group is not affected: you keep being notified until the group is unsubscribed.

**Unsubscribe** is only offered when at least one selected item is one you are subscribed to. **Subscribe** and **Unsubscribe** share the **Shift+F** shortcut (the menu shows it as **⇧F**), because only one of the two is offered at a time.

You can also unsubscribe from one item on its **Subscribers** tab: the button reads **Unsubscribe** while you are subscribed.

To see and remove all your subscriptions in one place, including **Remove all subscriptions**, see [My subscriptions](../my-work/subscriptions.md).

## Subscribe other people

You can subscribe other people to a document or folder from its **Subscribers** tab. Whether you may subscribe someone else is decided by infoRouter: if you are not allowed, it says why.

1. Open the document's or folder's properties and go to the **Subscribers** tab.
2. Click **Add people**. The user picker opens. People already subscribed are greyed out, marked **Already subscribed**.
3. Pick one or more people, then click **Subscribe** followed by the number of people.

Each person is subscribed to every event, including **New documents** for a folder. infoRouter says how many people were subscribed, and lists anyone who could not be, with the reason.

To unsubscribe someone, click the unsubscribe button beside their name (**Unsubscribe** followed by their name) and confirm with **Unsubscribe**. Your own row has no such button: use **Unsubscribe** at the top of the tab.

## Group subscriptions

You can subscribe a group to a document or folder. Every member of the group is then notified. This is new in version 9.

### Subscribe a group

1. Open the document's or folder's properties and go to the **Subscribers** tab.
2. Click **Add group**. A list of groups opens: the installation's groups and the groups of the library the item is in. Groups that are already subscribed are not listed.
3. For a folder, you can tick **Also subscribe the sub-folders inside**. This applies to the sub-folders that exist now; sub-folders added later are not covered.
4. Click the group.

The group is subscribed to every event, including **New documents** for a folder. If you are not allowed to subscribe the group, infoRouter says why.

### Change a group's events

On the **Subscribers** tab, each group is listed with its events. Click an event to switch it on or off. For a folder, tick or clear the group's **New documents**.

A group stays subscribed even when all its events are switched off. To stop its notifications altogether, unsubscribe it.

### Unsubscribe a group

1. On the **Subscribers** tab, click the unsubscribe button beside the group (**Unsubscribe** followed by the group's name).
2. For a folder, you can tick **Also unsubscribe it from the sub-folders and documents inside**.
3. Confirm with **Unsubscribe**.

The group's members stop being notified about the item. Anyone who is also subscribed in person stays subscribed.

## Send a document to its subscribers

**Send to subscribers**, in a document's **Subscribers** tab, e-mails everyone subscribed to the document's changes about it now, without waiting for the document to change. Use it to draw attention to a document that matters.

1. Open the document's properties and its **Subscribers** tab.
2. Click **Send to subscribers**. The confirmation says how many people and groups will get it.
3. Click **Send**.

Only subscribers who follow the **Change** event get it; each subscribed group is sent to its members, and disabled accounts get nothing. When nobody follows the document's changes, the button is greyed out and says so. If the server refuses, for example because subscription notifications are switched off, its reason stays in the window.

## See also

- [Notifications](overview.md)
- [My subscriptions](../my-work/subscriptions.md)
- [Folder properties](../library/folder-properties.md)
- [The properties panel](../metadata/properties-panel.md)
- [The clipboard](../library/clipboard.md)
- [Keyboard shortcuts](../get-started/keyboard-shortcuts.md)
