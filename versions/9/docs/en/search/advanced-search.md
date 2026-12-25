---
v9_status: reviewed
help_id: search.advanced-search
---

# Advanced search

Advanced search finds documents and folders by several criteria at once: text, name, location, owner, dates, status, custom properties and more. Use it when the search bar is not specific enough (see [Quick search](quick-search.md)).

<!-- screenshot: advanced-search-form | The Advanced search page: Search screens rail on the left, the query card with Containing text, Named, Document type and Custom properties, and the three collapsed sections below -->

## Open advanced search

1. Click the arrow beside **Search** in the search bar.
2. Choose **Advanced search**.

You can also press **Shift+S**, unless you turned off **Shift+letter shortcuts** (see [Keyboard shortcuts](../get-started/keyboard-shortcuts.md)).

**Back to Document Library** at the top left closes the page without searching.

## Run a search

1. Fill in one or more criteria (described below).
2. Click **Search**.

The results replace the list. Their header names each criterion you used, and says **Sorted by relevance** when infoRouter ranked the results itself. The back arrow in the header (**Back to advanced search**) returns to the form with your criteria still in it.

The buttons at the top of the form:

| Button | What it does |
|---|---|
| **Search** | Runs the search. |
| **Reset** | Empties every field and goes back to the full **Advanced Search** form. |
| **Last search** | Fills the form with the last advanced search you ran in this browser tab. Shown only when there is one. The form itself always opens empty. |
| **Save this search** | Keeps the criteria as a saved search or a search screen. Shown only to search administrators. See [Saved searches](saved-searches.md). |

### When nothing matches

infoRouter says **Nothing matched these criteria.**, lists the criteria you used, and offers ways to widen the search under **Try**:

- **Search every library instead of** the folder in **Look in**, when you set one.
- **Remove** one criterion at a time, for example **Remove author: Smith**. Each runs the search again without it.
- **Edit the criteria**, to go back to the form.

## The query

The card at the top holds what you are looking for.

| Field | What it matches |
|---|---|
| **Containing text** | Text inside documents. Use `*` as a wildcard. See [Search operators](search-operators.md) and [Ignored keywords](ignored-keywords.md). |
| **Named** | Document and folder names. Use `*` as a wildcard, for example `Acc*` or `*.pdf`. |
| **Document type** | Documents of one type. Click the field to pick from the list, or choose **Any document type**. |
| **Custom properties** | Documents with a property set, and conditions on its fields. See [Search by custom properties](#search-by-custom-properties) below. |

Below the query, three fields say where to look:

| Field | Options |
|---|---|
| **Search scope** | **Online only**, **All documents**, **Archive only**, **Include hiddens** (also searches hidden libraries). See [Archive libraries](../records/archive-libraries.md). |
| **Search for** | **Documents or folders**, **Folders only**, **Documents only**. |
| **Look in** | One folder. Click **Browse**, choose the folder and click **Look here**. **Include subfolders** (on by default) also searches the folders below it. **Clear** removes the folder, so every library is searched. |

## Search by custom properties

1. Click the **Custom properties** field.
2. Pick a property set. Only sets that apply to documents or folders are listed.
3. The set's fields appear below, one row each. For each field you want to search on, choose an operator, then type the value.
4. Click **Search**.

A field with no operator adds no condition, so you can fill in only the fields you need. Choosing another set, or clearing the field, removes the conditions of the previous set.

The operators depend on the field's type.

| Field type | Operators |
|---|---|
| Text | **Contains**, **Does not contain**, **Equal**, **Not equal**, **Empty**, **Not empty** |
| Number | **Equal**, **Not equal**, **At most**, **At least**, **Greater than**, **Less than**, **Between**, **Empty**, **Not empty** |
| Date | **On**, **On or after**, **On or before**, **Between**, **Empty**, **Any time**, and the presets below |
| Yes/no | **Equal**, **Empty**, **Not empty** |

**Between** finds a range. It shows two boxes, **From** and **To**, and a condition counts only when both are filled in.

The date presets need no value: **Today**, **Yesterday**, **Last 7 days**, **Next 7 days**, **Last week**, **This week**, **Next week**, **Last month**, **This month**, **Next month**. **Empty**, **Not empty** and **Any time** need no value either.

See [Property sets](../metadata/property-sets.md).

## More options

Three sections below the query hold the remaining criteria. They start closed. A closed section that holds a value says how many, for example **2 set**, and a section opens by itself when a saved search or **Last search** fills one of its fields.

### Identity & attributes

| Field | What it does |
|---|---|
| **Document ID** | The document's ID. |
| **Folder ID** | The folder's ID. |
| **Format** | The file format. Click the field to open **Document format**: **Common formats** are listed first, then **All formats**. Sort by **Description** or **Extension**, or type in the box to find one by name, extension or MIME type. **Any format** removes it. |
| **Size** | **At least** or **At most** a size in **KB**. |
| **Importance** | **Equal**, **At least** or **At most** a level: **Low**, **Normal**, **High**, **Vital**. |

### Ownership & metadata

| Field | What it does |
|---|---|
| **Owned by** | Documents owned by one person. Click the field and choose them in the **Owned by** list, then click **Choose owner**. |
| **Author** | The author recorded on the document. |
| **Source** | The source recorded on the document. |
| **Language** | The document's language, picked from a list. |
| **Tag text** | Text in the document's tag. |
| **Folder description** | Text in a folder's description. Use `*` as a wildcard. |
| **Search by date** | One date of the document, compared as described below. |

**Search by date** first asks which date: **Date created**, **Date modified**, **Created or modified**, **Retain until**, **Completed on**, **Declassify on**, **Downgrade on**, **Last ISO review date**, **Next ISO review date** or **Destroy date**. Then choose how to compare it:

| Operator | What to enter |
|---|---|
| **On**, **On or after**, **On or before** | One date. |
| **Between** | A start date and an end date. |
| **Today** | Nothing. |
| **In the last**, **In the next** | A number and a unit: **days**, **weeks**, **months** or **years**. For example, **In the last** 30 **days**. |

### Status & classification

| Field | Options |
|---|---|
| **Publish status** | **Any**, **Unpublished**, **Published** |
| **Document status** | **Any**, **Not checked out**, **Checked out**, **Checked out by me** |
| **R&D schedule** | Documents under one retention and disposition schedule, picked from a list. See [Retention](../records/retention.md). |
| **Classification** | **Any**, **No markings**, **Declassified**, **Confidential**, **Secret**, **Top secret** |
| **View criteria** | **Any**, **Documents I have not viewed**, **Updated documents** (with a version newer than the one you last viewed), **Unchanged documents** (you have viewed the latest version) |
| **AI-generated fields** | **Any**, **Has AI-generated fields**, **Has specific AI-generated fields…**, **Has every AI-generated field**, **Has no AI-generated fields**, **Has extracted data to review** |

**Has specific AI-generated fields…** shows a row of buttons, one per kind of field infoRouter Connect can write. Pick the ones you want: the search finds documents that carry every one you picked. See [infoRouter Connect](../integrations/inforouter-connect.md).

## Search screens

The **Search screens** list on the left (above the form in a narrow window) offers ready-made forms. **Advanced Search** is the full form. Each search screen below it shows only some fields, and may come with values already filled in. Click one to use it, fill in or change its fields, and click **Search**. **Reset** goes back to **Advanced Search**.

Search administrators create, edit and delete search screens. See [Search screens](search-screens.md).

## See also

- [Searching](overview.md)
- [Quick search](quick-search.md)
- [Saved searches](saved-searches.md)
- [Search operators](search-operators.md)
- [Ignored keywords](ignored-keywords.md)
