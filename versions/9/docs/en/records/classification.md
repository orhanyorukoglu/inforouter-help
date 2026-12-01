---
v9_status: reviewed
help_id: records.classification
---

# Classification

A classification level marks how sensitive a document or folder is. infoRouter records every change to the marking in a classification log: who changed it, when, from what to what, and why.

The levels are:

| Level | Downgrade and declassify dates |
|---|---|
| **No Markings** | Not used. This is what an item without a marking shows. |
| **Declassified** | Not used. |
| **Confidential** | Optional. |
| **Secret** | Optional. |
| **Top Secret** | Optional. |

**Downgrade on** is the date the item is due to move to a lower level. **Declassify on** is the date it is due to be declassified.

Guests do not see an item's classification.

## See an item's classification

**A document.** Open the document's properties. On the **General** tab, open the **Classification settings** card.

**A folder.** Open the folder's properties. On the **General** tab, open the **Classification** card. While the card is closed, its header still shows the folder's marking, unless it is **No Markings**.

Both cards show the **Classification level**, **Downgrade on** and **Declassify on**. A date that is not set shows **—**.

<!-- screenshot: records-classification-card | Document properties, General tab, Classification settings card open showing a Confidential level with dates and the View classification log link -->

## Change the classification

1. Open the **Classification settings** card (document) or **Classification** card (folder) as described above.
2. Click **Edit**.
3. Choose the **Classification level**.
4. For **Confidential**, **Secret** and **Top Secret**, set **Downgrade on** and **Declassify on** if you need them. For **No Markings** and **Declassified** the two dates are greyed out, and any dates the item had are cleared.
5. Optionally, enter a **Reason** (up to 255 characters) and an **Agency**, the responsible agency or unit (up to 64 characters).
6. Click **Save**.

infoRouter confirms with **Classification updated.**

!!! note "Reason and agency go to the log only"
    The reason and agency are recorded in the classification log, not on the document or folder. That is why both fields start empty every time you edit.

Finish or cancel any other edit in the properties pane before you start this one.

If your administrator has infoRouter ask for your password again before this action, the **Confirm your password** window opens first. See [When infoRouter asks for your password again](../get-started/signing-in.md#when-inforouter-asks-for-your-password-again).

## View the classification log

Click **View classification log** under the classification card. The **Classification log** window lists every change for that document or folder, newest first. The most recent change is marked **Latest**.

Each entry shows:

- **Changed by**: who made the change, and when.
- The level before the change and the level after it.
- **Downgrade on** and **Declassify on**, before and after. These rows appear only when one of the two dates was set.
- **Reason** and **Agency**, when they were entered.

On a folder, the log also lists changes to the folders and documents below it. Those entries start with the object's name, **Folder** or **Document**, and its path.

If the marking has never changed, the window says **No classification changes recorded for this document** (or folder).

The same log is also available as the **Classification log** report on the **Logs & reports** tab of the properties pane, for both documents and folders. See [Logs and reports](logs-and-reports.md).

<!-- screenshot: records-classification-log | Classification log window for a document with two or three entries, the newest marked Latest, showing a level change, dates and a reason -->

## See also

- [Properties panel](../metadata/properties-panel.md)
- [Cutoff](cutoff.md)
- [Logs and reports](logs-and-reports.md)
