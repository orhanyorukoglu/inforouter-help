---
v9_status: reviewed
help_id: library.folder-properties
---

# Folder properties and rules

A folder's properties show what it is, who owns it, which rules apply to it and how it is protected. They open in the viewer pane, titled **Folder properties**, with a row of tabs: **General**, **Rules**, **Retention**, **Security**, **Statistics**, **Subscribers**, **Logs & reports** and **Connect**.

<!-- screenshot: folder-properties-general | Folder properties in the viewer pane, General tab, General card open -->

## Open a folder's properties

Any of these works:

- In the list, open the folder's row menu and choose **Properties**.
- From the **Tools** menu, choose **Folder properties**. With one item selected you get its properties; with nothing selected you get the properties of the folder you are in.
- Press **Alt+Enter** (**⌥↵** on a Mac).

If you are signed in as a guest, you see only the **General** tab, without the **Classification** card.

## General

The **General** tab holds several cards. Only **General** is open at first; click a card's title to open or close it.

### General

| Field | What it means |
|---|---|
| **Folder name** | The folder's name. |
| **Description** | What the folder is for, or **—**. |
| **Folder ID** | The folder's number in infoRouter. |
| **Creation date** | When the folder was created. |
| **Owner** | Who owns the folder. When the server has them, the owner's e-mail address (a link) and mobile number follow, and **Disabled** marks an owner whose account is disabled. |

To change the name or description:

1. Click **Edit** on the **General** card.
2. Change **Folder name** and **Description**. The fields show how many characters you have left.
3. Click **Save**.

The folder name cannot be empty. If you switch to another folder, tab or page with changes not yet saved, infoRouter asks whether to save them.

To give the folder a new owner, click **Edit**, then **Change…** beside **Owner**. The owner changes on its own, without waiting for **Save**. See [Changing the owner](../documents/changing-owner.md).

If you are not allowed to change the folder, **Edit** (or **Change…**) is greyed out; hold the pointer over it to see why. A folder that has been cut off keeps its name, description and custom properties as they are (see [Cutoff](../records/cutoff.md)).

### Classification

Shows the folder's **Classification level**, **Downgrade on** and **Declassify on**. When the folder carries a marking, the card's title shows it even while the card is closed.

To change it:

1. Click **Edit** on the **Classification** card.
2. Choose a **Classification level**: **No Markings**, **Declassified**, **Confidential**, **Secret** or **Top Secret**.
3. For **Confidential**, **Secret** and **Top Secret**, set **Downgrade on** and **Declassify on** if needed. The two dates are greyed out for the other levels.
4. Fill in **Reason** and **Agency**.
5. Click **Save**.

**Reason** and **Agency** are recorded in the classification log, not on the folder, so they start empty every time you edit. The card links to that log. See [Classification](../records/classification.md).

### Cutoff date

Shows the folder's cutoff date, or **—**. When the folder has one, the card's title shows the date even while the card is closed.

To set or change the cutoff date:

1. On the **Cutoff date** card, click **Set date…** (or **Change…** if there is one already).
2. Pick the date.
3. Turn on **Apply to subfolders** to give every folder below this one the same date, and **Apply to documents** to give it to the documents in this folder (and in the subfolders, if you turned that on too).
4. Click **Apply**.

If some items below the folder could not take the date, infoRouter says how many and names the first. If this folder itself is refused, the form stays open with the reason, so you can try again.

To remove the cutoff date:

1. Click **Remove** on the **Cutoff date** card.
2. In the **Remove cutoff date** window, turn on **Also remove from subfolders** and **Also remove from documents** if the date should go from those too.
3. Click **Remove**.

What a cutoff date means is explained in [Cutoff](../records/cutoff.md).

### Custom properties

The property sets applied to the folder, with their values. See [Custom property sets](../metadata/property-sets.md).

### Associations

Links between this folder and other folders or documents. Click a linked document's location (**Go to folder**) to open the folder it is in. If there are none, the card says **No associations**.

To add an association:

1. On the **Associations** card, click **Add**.
2. In the **Add association** window, click **Select…** beside **Target document or folder** and pick the item, then click **Associate**.
3. Click **Add**.

A folder's associations are always **Related**, whatever the **Association type** list offers.

To remove one, click its delete button (**Remove association**) and confirm with **Remove**. This cannot be undone.

## Rules

Folder rules decide what may be done in a folder. The **Rules** tab shows them in three groups.

**Permissions.** Each rule reads **Allows** or **Disallows**:

| Rule | What it controls |
|---|---|
| **New Documents** | Adding documents to the folder. |
| **New Folders** | Creating folders in it. |
| **Document Deletes** | Deleting its documents. |
| **Folder Deletes** | Deleting its folders. |
| **Checkouts** | Checking its documents out. |
| **Checkins** | Checking its documents in. |
| **Classified Documents** | Keeping documents that carry a security classification in the folder. |

**Allowable file types.** **File extensions** lists the file types that may be added to the folder. **All types allowed** means there is no limit.

**Auto prompt property set.** **Property set** names the property set a new document in this folder is prompted for, or **None**.

<!-- screenshot: folder-properties-rules | Folder properties, Rules tab, read view with Permissions, Allowable file types and Auto prompt property set -->

### Change a folder's rules

1. On the **Rules** tab, click **Edit**.
2. Set each rule under **Permissions** to **Allows** or **Disallows**.
3. In **File extensions**, type `*` for all types, or a list separated by commas, for example `.pdf,.docx,.xlsx`.
4. Under **Auto prompt property set**, choose a **Property set**, or **None**. The list offers only the property sets this folder's library may use. A set already chosen stays in the list.
5. To give the subfolders the same changes, turn on **Include subfolders**. It appears once you have changed something.
6. Click **Save**.

Only the rules you changed are saved. If you are not allowed to change the folder's rules, **Edit** is greyed out; hold the pointer over it to see why.

## Retention

The folder's retention and disposition schedule: **Schedule**, **Retain until** and **Disposition date**. Use **Set schedule…** (or **Change…**) to apply one and **Remove** to take it off; both ask whether to include the subfolders and documents. This tab needs the **Compliance** module; without it, the tab says so. See [Retention schedules](../records/retention.md).

## Security

The folder's access list: who may do what in it. If you are not allowed to see the list, the tab shows the server's reason and, under **Your access**, what you yourself may do in the folder. See [Access lists](../security/access-lists.md).

## Statistics

Counts for the folder: **Subfolders**, **Total documents**, **Checked out**, **Total size**, and the documents under the folder that were registered in the last 30, 60 and 90 days (**Registered (30 days)**, **Registered (60 days)**, **Registered (90 days)**). They are counted when you open the tab; click the card's refresh button to count again.

## Subscribers

Who is notified when something happens in the folder.

- Click **Subscribe me** to subscribe yourself, or **Unsubscribe** to stop.
- Once subscribed, click the events in your own row to turn them on or off: **Read**, **Change**, **Update**, **Check out**, **Check in**, **Approve**, **Reject**, **Comment**, **Move** and **Delete**. Turn on **New documents** to hear about documents added to the folder.
- Before you subscribe, you can tick **Subscribe me to the sub-folders too** to cover the folders that exist now. Later folders are not covered. The choice is made when you subscribe and is not shown on your row afterwards.
- Each subscriber's row shows how their notification e-mail arrives, for example the e-mail format, the language and whether the document is attached. A subscriber whose account is disabled is marked **Disabled account**, because no notifications are sent to it.
- Other subscribers' rows show only the events they chose.
- To subscribe other people, click **Add people** and pick them in the user picker. Each person's row has an unsubscribe button. See [Subscribe other people](../notifications/subscriptions.md#subscribe-other-people).
- Groups can subscribe too: click **Add group** and pick one (**Also subscribe the sub-folders inside** covers the folders below). To remove a group, confirm **Unsubscribe group**; **Also unsubscribe it from the sub-folders and documents inside** removes it there as well.

See [Subscriptions](../notifications/subscriptions.md).

## Logs & reports

The folder's activity logs and reports. See [Logs and reports](../records/logs-and-reports.md).

## Connect

The folder's infoRouter Connect settings. Only an administrator or a manager of the folder's library can change these settings; everyone else sees them read-only. Connect is licensed separately: without it, the tab says so. See [infoRouter Connect](../integrations/inforouter-connect.md).

## See also

- [Folders](folders.md)
- [Access lists](../security/access-lists.md)
- [Retention schedules](../records/retention.md)
- [Cutoff](../records/cutoff.md)
