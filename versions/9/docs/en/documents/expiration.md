---
v9_status: reviewed
help_id: documents.expiration
---

# Expiration dates

An expiration date marks the day a document stops being current. Once the date has passed, the document shows an **Expired** pill in the document list, so readers know not to rely on it. Point at the pill to see the date it expired.

You can set an expiration date on one document or on many at once. For a single document you can also have someone notified a number of days before it expires.

A document's expiration date is shown in the **Expiration date** row of the **General** card on the **Properties** tab (see [The properties panel](../metadata/properties-panel.md)). It shows **—** when the document has none.

## Set or remove the date on several documents

1. Select one or more documents in the list.
2. Open the **Advanced** menu in the toolbar and choose **Expiration date**.
3. In the **Set expiration date** window, under **Action**, choose:
    - **Set date** to give the documents an expiration date. Pick it in **Expiration date**.
    - **Remove date** to clear the expiration date from the documents.
4. Click **Apply** (or **Remove**).

The button shows its progress while infoRouter works through the documents. A message then tells you how many documents were changed, and the server's reason if any of them failed.

Expiration applies to documents only. If your selection includes folders, the window tells you how many will be skipped.

This window sets the date only. To have someone notified before a document expires, edit the document's expiration on its own, as below.

The **Advanced** menu is not offered on a phone.

<!-- screenshot: expiration-bulk | Set expiration date window with two documents selected, Set date chosen and a date picked -->

## Edit one document's expiration and notice

1. Open the document and go to the **Properties** tab.
2. On the **General** card, click **Edit** in the **Expiration date** row.
3. In the **Expiration date** window, fill in:

    | Field | What it does |
    |---|---|
    | **Expires on** | The expiration date. Required. |
    | **Notify** | The person to tell before the document expires. Click **Choose…** to pick them from the user list, and **Notify them** to confirm. **Change…** picks someone else; the **×** beside the name clears it. |
    | **Days before** | How many days before the expiration date the notice is sent. A whole number. |

4. Click **Save**.

**Notify** and **Days before** go together: fill in both for a notice, or leave both empty for none. If you fill in only one, the window asks you to choose both or neither.

!!! note "The notice is not shown back"
    **Notify** and **Days before** always open empty, even when the document already has a notice. Whatever they say when you click **Save** replaces the document's notice. Leave them empty and save, and the document has no notice.

<!-- screenshot: expiration-single | Expiration date window for one document, with a date, a person to notify and Days before filled in -->

### Remove one document's expiration

When the document already has an expiration date, the **Expiration date** window shows **Remove expiration**. Click it to clear the date. This also removes any notice.

If the server refuses a change, its reason is shown in the window, which stays open.

## Keyboard shortcut

| Action | Keys |
|---|---|
| Set expiration date | ++alt+x++ |

It opens the **Set expiration date** window for the selected documents. Because it uses Alt, it works even when the single-letter shortcuts are switched off (see [Keyboard shortcuts](../get-started/keyboard-shortcuts.md)).

## See also

- [The properties panel](../metadata/properties-panel.md)
- [Retention and disposition](../records/retention.md)
- [Completion status](completion-status.md)
