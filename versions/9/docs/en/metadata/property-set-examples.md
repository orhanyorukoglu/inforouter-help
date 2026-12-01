---
v9_status: reviewed
help_id: metadata.property-set-examples
---

# Custom property set examples

A custom property set is a group of fields you fill in on a document or folder, such as a project's customer or an invoice's amount. Once the values are in, advanced search can find documents by them. The two examples below show how that works.

The property sets themselves are set up in the Control Panel (see [Property sets](../admin/property-sets.md)). The sets and fields below are examples: your installation has its own.

## Example 1: Project documents

You keep documents for several customer projects and want to find them by project details. A property set named "Project" could have these fields:

| Field | Kind of value | Example value |
|---|---|---|
| Project Name | Text | Website Redesign |
| Customer Name | Text | ACME Corporation |
| Section | Text, picked from a drop-down list | Development |
| Country | Text | United States |
| Contract Date | Date | Jan 15, 2026 |

To find the development documents for ACME Corporation:

1. Open advanced search and click the **Custom properties** field.
2. Pick **Project**. Its fields appear below, one row each.
3. On **Customer Name**, choose **Equal** and type `ACME Corporation`.
4. On **Section**, choose **Equal** and type `Development`.
5. Click **Search**.

Only documents whose Project values match both conditions are returned. Fields you leave without an operator add no condition.

## Example 2: Invoices

You keep invoices in many folders and want to find specific ones quickly. A property set named "Invoice" could have these fields:

| Field | Kind of value | Example value |
|---|---|---|
| Invoice Number | Text | INV-2026-0542 |
| Invoice Amount | Number | 1500 |
| Invoice Date | Date | Mar 15, 2026 |
| Customer Name | Text | ACME Inc. |
| Paid | Yes or no | No |

To find ACME's invoices over 1300:

1. Open advanced search and pick **Invoice** in the **Custom properties** field.
2. On **Customer Name**, choose **Equal** and type `ACME Inc.`.
3. On **Invoice Amount**, choose **Greater than** and type `1300`.
4. Click **Search**.

To find this month's invoices instead, choose **This month** on **Invoice Date**. It needs no value.

## The operators for each kind of field

The operators offered depend on the kind of value the field holds.

| Field holds | Operators |
|---|---|
| Text | **Contains**, **Does not contain**, **Equal**, **Not equal**, **Empty**, **Not empty** |
| Numbers | **Equal**, **Not equal**, **At most**, **At least**, **Greater than**, **Less than**, **Between**, **Empty**, **Not empty** |
| Dates | **On**, **On or after**, **On or before**, **Between**, **Empty**, **Any time**, **Today**, **Yesterday**, **Last 7 days**, **Next 7 days**, **Last week**, **This week**, **Next week**, **Last month**, **This month**, **Next month** |
| Yes or no | **Equal**, **Empty**, **Not empty** |

**Between** shows two boxes, **From** and **To**. **Empty**, **Not empty**, **Any time** and the named periods (such as **Today** or **Last month**) need no value.

## Filling in the values

Values are added on the document's or folder's properties, in the **Custom properties** card of the **General** tab:

1. Click **Add** on the **Custom properties** card.
2. In the **Add custom property set** window, choose the set under **Property set**.
3. Fill in the fields. Fields marked as required must be filled in, and at least one value must be entered.
4. Click **Add property set**.

Only sets that apply to documents (or, on a folder, to folders) are offered. A set limited to some libraries is offered only in those.

To change the values later, click **Edit** on the set and then **Save property set**. To remove them, click **Delete** and confirm. Deleting cannot be undone.

See [Custom property sets](property-sets.md) for the full steps.

<!-- screenshot: property-set-examples-search | Advanced search with the Custom properties field set to an example "Invoice" set, its fields listed below, Customer Name set to Equal and Invoice Amount set to Greater than -->

## See also

- [Custom property sets](property-sets.md)
- [The properties panel](properties-panel.md)
- [Advanced search](../search/advanced-search.md)
- [Property sets](../admin/property-sets.md)
