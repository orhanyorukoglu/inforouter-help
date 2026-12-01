---
v9_status: reviewed
help_id: admin.library-policies
---

# Library policies

Policies set the rules for a whole library, and who may perform each action whatever the folder permissions say. Each library has its own policies.

You need one of these roles:

- **Administrator** or **Policy Manager**: you can open and change the policies of every library.
- **Library manager**: you can open the policies of the libraries you manage. You can change them only while **Library managers edit policy** is on in **Application Parameters** (see [Settings](settings.md)). Otherwise infoRouter refuses the save and says so.

## Open a library's policies

1. In the Control Panel, click **Libraries**.
2. Click the library's name.
3. Open the **Policies** tab.

The tab has two parts: **Library rules** and **Action policies**.

<!-- screenshot: admin-library-policies | Control Panel, a library's page on the Policies tab, Action policies open on the Documents category -->

## Library rules

Library rules are switches. Turn one on or off, then save (see [Save your changes](#save-your-changes)).

**Anonymous users**

| Rule | What it does |
|---|---|
| **Hide incomplete** | Hide incomplete documents from anonymous users. |
| **Hide unapproved** | Hide unapproved documents from anonymous users. |
| **Hide expired** | Hide expired documents from anonymous users. |
| **Hide unpublished** | Hide unpublished documents from anonymous users. |

When the Anonymous Access module is not active, the page says so. You can still turn these rules on, to hide more, but you can't turn them off.

**Read only users**

| Rule | What it does |
|---|---|
| **Hide incomplete** | Hide incomplete documents from readers. |
| **Hide unapproved** | Hide unapproved documents from readers. |
| **Hide expired** | Hide expired documents from readers. |
| **Hide unpublished** | Hide unpublished documents from readers. |

**Publishing requirements**

| Rule | What it does |
|---|---|
| **Require document type** | Require a document type when publishing. |
| **Require retention** | Require a retention period when publishing. |
| **Require completion** | Require completion before publishing. |
| **Require approval** | Require approval when publishing. |
| **Require no expiration** | The document must not be expired when publishing. |

See [Publishing](../documents/publishing.md) for how documents are published.

**Other settings**

| Rule | What it does |
|---|---|
| **Disallow drag & drop** | Disable drag-and-drop file uploads. |

## Action policies

Action policies decide who may perform each action in the library. The actions are grouped in categories. Click a category to see its actions; the number beside it is how many it holds.

| Category | Actions |
|---|---|
| **Documents** | **Create document**, **Check out documents**, **Check in documents**, **Delete documents**, **Delete document versions**, **Force check-in documents**, **Change document properties**, **Add comments to documents**, **Change or delete document comments**, **Read documents**, **Access to document versions** |
| **Folders** | **Create folders**, **Delete folders**, **Set folder rules**, **Change folder properties**, **Compact folders** |
| **Security & ownership** | **Read security list**, **Change security**, **Change ownership**, **Read document comments**, **Read subscriber list** |
| **Metadata** | **Add/Change metadata**, **Delete metadata**, **Set document type**, **Change document type**, **Change retention period**, **Change classification**, **Change document completion status** |
| **Tasks & workflows** | **Create document tasks**, **Remove document tasks**, **Submit documents to workflow**, **Remove/Stop workflow** |
| **Logs & reports** | **Read document review log**, **Read document view log**, **Read document SOX logs**, **Read document iso/periodic review logs**, **Read document classification logs**, **Delete classification logs** |
| **Miscellaneous** | **Move items within the library**, **Move items to other libraries**, **Add/Remove subscriptions** |

Each action has these columns:

| Column | What it means |
|---|---|
| **Anonymous** | Anonymous (not signed-in) visitors may perform this action. |
| **Manager** | The library's managers may perform this action. |
| **Owner** | The owner of the document or folder may perform this action. |
| **Sub-Owner** | The owner of the item the action is about may perform it, even without the permission: the user who checked the document out (check in), the comment's author (change or delete comments), the user who assigned the task (remove task). It has no effect on other actions. |
| **Min. Permission** | The lowest access right a user needs on the item to perform this action. |
| **Log Action** | Record every time this action is performed in the activity log. |

A **—** in a cell means that setting does not apply to that action.

**Min. Permission** offers only the rights that make sense for the action, from this list: **No Access**, **List**, **Read**, **Add**, **Add & Read**, **Change**, **Full Control**. Some actions also offer **Roles only**: then no access right decides the action, only the roles ticked beside it (**Anonymous**, **Manager**, **Owner**, **Sub-Owner**). Access rights themselves are set on the library's access lists (see [Access lists](../security/access-lists.md)).

Some actions are always logged. Their **Log Action** box is ticked and can't be changed.

When the Anonymous Access module is not active, you can clear an **Anonymous** box but not tick one.

### Example: only managers delete documents

1. Open the **Action policies** part and click **Documents**.
2. In the **Delete documents** row, make sure **Manager** is ticked and clear **Owner**.
3. Set **Min. Permission** to **Roles only**, if the action offers it, so that no access right is enough on its own.
4. Click **Save**.

## Save your changes

Changes are not applied until you save. While anything is unsaved, a bar at the bottom of the page counts the changes (for example **3 unsaved changes**).

- Click **Save** to apply them. infoRouter confirms with **Library policies updated**.
- Click **Discard** to go back to what is saved.

If you try to leave the page with unsaved changes, infoRouter asks first.

To load the policies again from the server, click the refresh button (**Refresh policies**).

## Reset to defaults

**Reset to defaults** puts every action policy back to infoRouter's built-in default and switches every library rule off. Later changes to the defaults apply to this library too.

1. Save or discard any changes first. The button is not available while you have unsaved changes.
2. Click **Reset to defaults**.
3. Confirm with **Reset policies**.

When the Anonymous Access module is not active, the anonymous rules and the **Anonymous** column are kept as they are.

## See also

- [Libraries](libraries.md)
- [Users and roles](users-and-roles.md)
- [Settings](settings.md)
- [Audit logs](audit-logs.md)
- [Access lists](../security/access-lists.md)
- [Publishing](../documents/publishing.md)
