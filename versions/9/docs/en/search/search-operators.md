---
v9_status: reviewed
help_id: search.search-operators
---

# Search operators

Operators make a search of document contents more precise. They work when you search the text inside documents: the search box at the top of the page in **By content** mode, and the **Containing text** field of **Advanced search**.

A search by name works differently. See [Searching by name](#searching-by-name) below.

## Several words

When you type several words, a document must contain all of them. `budget report` finds documents that contain both "budget" and "report", anywhere in the text.

## AND, OR and NOT

| Operator | What it does | Example |
|---|---|---|
| **AND** | Both words are required. The same as leaving a space. | `budget AND report` |
| **OR** | Either word is enough. | `invoice OR receipt` |
| **NOT** | Leaves out documents that contain the word after it. | `policy NOT draft` |

The operators can be typed in capitals or in lower case.

A minus sign does not leave a word out: `budget -report` still finds documents that contain "report". Use **NOT** instead.

## Exact phrases

Put words in quotes to find them together and in that order. `"annual report"` finds documents with the words "annual report" side by side, but not documents where they are apart or in the other order.

## Wildcards

Put `*` at the end of a word to find every word that starts with it. `budg*` finds words such as "budget" and "budgets".

These do not work:

- `*` at the start of a word, such as `*port`. It finds nothing.
- `?` for a single character, such as `te?t`. It finds nothing.

## Combining operators

Operators are read from left to right, and brackets do not change that order.

| Search | Read as |
|---|---|
| `budget AND report OR plan` | (budget AND report) OR plan |
| `budget AND (report OR plan)` | (budget AND report) OR plan, the same as above |

To find budget documents that mention either a report or a plan, run two searches: `budget report` and `budget plan`.

## Searching by name

The search box in **By name** mode, and the **Named** field of **Advanced search**, match the text you type against document names. Upper and lower case don't matter.

| Search | What it finds |
|---|---|
| `annual report` | Names that contain "annual report" anywhere, such as "Wyoming Annual Report.email". |
| `Annual*` | Names that start with "Annual". |
| `*.pdf` | Names that end in ".pdf". |
| `*report*` | Names that contain "report" anywhere. |

Text without `*` is found anywhere in the name. Once you add a `*`, the pattern must match the whole name: `report*` finds names that start with "report", not names that only contain it.

**AND**, **OR**, **NOT**, quotes and `?` are not read as operators in a name search.

## Comparing numbers and dates

You don't type comparison signs. In **Advanced search**, you pick the comparison from a list beside the field.

| Field | Comparisons offered |
|---|---|
| **Size** (in KB) | **At least**, **At most** |
| **Importance** | **Equal**, **At least**, **At most** |
| **Search by date** | **On**, **On or after**, **On or before**, **Between**, **Today**, **In the last**, **In the next** (a number of days, weeks, months or years) |
| A number field of a custom property set | **Equal**, **Not equal**, **At most**, **At least**, **Greater than**, **Less than**, **Between**, **Empty**, **Not empty** |
| A date field of a custom property set | **On**, **On or after**, **On or before**, **Between**, **Empty**, **Any time**, **Today**, **Yesterday**, **Last 7 days**, **Next 7 days**, **Last week**, **This week**, **Next week**, **Last month**, **This month**, **Next month** |
| A yes/no field of a custom property set | **Equal**, **Empty**, **Not empty** |
| A text field of a custom property set | **Contains**, **Does not contain**, **Equal**, **Not equal**, **Empty**, **Not empty** |

See [Advanced search](advanced-search.md) for the rest of the form.

## Tips

- Add words to narrow the results, or use **OR** to widen them.
- Use **NOT** to leave out documents you don't want.
- Use quotes when the words must appear together.
- Some common words are left out of a search. See [Ignored keywords](ignored-keywords.md).

## See also

- [Searching](overview.md)
- [Quick search](quick-search.md)
- [Advanced search](advanced-search.md)
- [Ignored keywords](ignored-keywords.md)
