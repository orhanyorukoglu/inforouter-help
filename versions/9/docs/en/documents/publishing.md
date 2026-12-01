---
v9_status: reviewed
help_id: documents.publishing
---

# Publishing rules

A document's publishing rule decides which of its versions readers get when they open or download it. You can keep checking in new versions while readers go on seeing the one you published. For versions themselves, see [Document versions](versions.md).

## The rules

| Rule | Which version readers get |
|---|---|
| **Latest** | Always the newest version. **Set publishing rules** starts on this rule. |
| **Last approved** | The most recent approved version. |
| **Tagged version** | The version with the release tag you enter in **Release tag**. |
| **Specific version** | The version whose number you enter. Only offered when you set the rule for one document. |
| **Unpublished** | None. The document is hidden from readers. |

You need the right to set publishing rules on the document. If you don't have it, infoRouter says so when you apply the rule.

## Set the rule for one or more documents

1. Select the documents in the list. You can also select folders: the rule is then applied to every document in them and in their subfolders.
2. Choose **Advanced › Publishing rules**, or press ++alt+p++.
3. In **Set publishing rules**, choose a **Publishing rule**.
    - For **Tagged version**, type the **Release tag** (up to 128 characters).
    - For **Specific version**, type the **Published version number**. This is the internal version number, not the dotted one you see in the list: for example **1000001** for version 1.0.1.
4. Click **Apply**.

<!-- screenshot: set-publishing-rules | Set publishing rules dialog for two selected documents, Publishing rule set to Tagged version, Release tag filled in -->

When you select folders, the dialog first counts their documents and tells you how many the rule will be applied to, for example "Will apply to 12 documents across 2 folders and 3 subfolders." **Apply** stays unavailable until the count is done.

While the rule is being applied, the button shows the progress, for example **Applying… 3/12**. When it finishes, infoRouter tells you how many documents were updated. If some could not be updated, it says how many failed and gives the reason for the first one.

**Specific version** is not in the list when more than one document is selected, because version numbers differ from one document to another.

## Change the rule from the document's properties

1. Open the document and go to the **Properties** tab.
2. In the **Publishing rules** card, click **Edit**.
3. Choose the **Publishing rule**. For **Tagged version**, fill in **Release tag**. For **Specific version**, fill in **Internal version #** (for example **1000001** for 1.0.1).
4. Click **Save**, or **Cancel** to leave the rule as it was.

The same card shows the **Latest version number**, the **Latest version checksum**, the **Published version**, the current **Publishing rules** and the **Version count**. With **Specific version**, the rule shows the pinned version in brackets, for example **Specific version [1.0.1]**.

## Publish one particular version

You can also publish a version directly. Open the version's details from its version number and click **Publish this version**. See [Document versions](versions.md#open-a-versions-details).

When you check in a document, turn on **Do not publish this version** to save the new version without publishing it. See [Checking documents out and in](check-out-and-check-in.md).

## Unpublished documents

A document whose rule is **Unpublished** shows an **Unpublished** pill in the **Status** column of the list, and its name and icon are dimmed. Point at the pill to read why: "Hidden from read-only users until it is published". A document can be unpublished and checked out at the same time; both pills are shown.

To publish it again, set its rule back to **Latest** or any other rule.

## See also

- [Document versions](versions.md)
- [Checking documents out and in](check-out-and-check-in.md)
- [Document properties](../metadata/properties-panel.md)
- [Library policies](../admin/library-policies.md)
