---
v9_status: reviewed
help_id: admin.audit-logs
---

# Audit logs

infoRouter records what happens to documents and folders, and who signs in. The Control Panel shows these records on two pages:

- **Activity Logs** (under **Reports**): check-ins, check-outs, new documents and folders, new versions, deletes, ownership changes, dispositions and security changes, across all libraries.
- **System Logs** (under **System Monitoring**): successful sign-ins, failed sign-in attempts, system errors and notifications.

To open either page you need the Administrator or Audit Manager role in the Control Panel (see [Users and roles](users-and-roles.md)).

## Activity Logs

<!-- screenshot: admin-activity-logs | Activity Logs page, Check-ins selected, Last 30 days, All libraries, a page of entries in the grid -->

### View an activity log

1. In the Control Panel, open **Reports** > **Activity Logs**.
2. Choose the log in the first box. It opens on **Check-ins**.
3. Choose a period: **Last 7 days**, **Last 30 days** (the default), **Last 90 days**, **Last 6 months**, **Last year**, or **Custom range** to enter a start and end date.
4. To look at one library, choose it in the library box. **All libraries** shows them all.
5. To narrow to a folder, type its path in the path box, for example `\Accounting\Invoices`. Choosing a library fills this box with the library's path for you.

The grid shows the entries newest first. Click a column heading to sort by it.

### The logs

| Log | What it records |
|---|---|
| **Check-ins** | Documents checked in. |
| **Checkouts** | Every check-out, with the document, who checked it out and when. A document checked out twice is listed twice, and checking it back in does not remove it, so this is a history, not a list of what is checked out now. This log has no period: the date range box is not shown. |
| **Deletes** | Documents and folders deleted. An **Action** column says what became of each one: **In recycle bin**, **Deleted for good** or **Restored**. |
| **New documents and folders** | Documents and folders created. A **Type** box lets you show **All types**, **Documents** or **Folders**. |
| **New versions** | New versions of documents. |
| **Version deletes** | Document versions deleted. |
| **Ownership changes** | Changes of owner on documents and folders. |
| **Dispositions** | Documents and folders disposed of under a retention schedule. |
| **Security changes** | Changes to the access list of a document or folder. See below. |

Each entry shows the **Date**, the **Name** of the document or folder, its **Path** and the **User** who did it. Logs that cover both documents and folders also show the **Type**. To give names more room, fold the **Path** column with the button in its heading.

### Security changes

The **Security changes** log needs a library or folder path. Until you enter one, the page says **Enter a path to search**.

1. Choose **Security changes**.
2. Type a path in the path box, for example `\Accounting`, or choose a library.
3. To see only the changes one person made, type their user name in the **User name** box.

### Text in the filter boxes

The path and user name boxes ask the server for matching entries. They take effect once you have typed at least 3 characters; until then the page says **Type at least 3 characters to filter.**

The **Filter results…** box narrows the entries already loaded. It matches the name, path, user, type, library and ID.

### See the details of an entry

Click an entry, or its date. The **Log entry details** window shows the name and path, the type, user, library, the object, user and library IDs, the version and comments when there are any.

For a security change it also shows whether the access list was **Inherited**, whether **Anonymous Access** was allowed, the access given to **Everyone**, and the access given to each group (**Groups**) and each user (**Users**) as it was set.

### Export a log

Click **Export** and choose **Export to Excel** or **Export to CSV**. The file holds the entries that match the current filters, all pages, not only the one on screen.

### Choose what is logged

infoRouter writes an entry only for actions that are logged in the library where they happen. Each library's policies have a **Log Action** column, "Record every time this action is performed in the activity log." An action that is not logged there leaves no entry in these logs. To change it, open the library's **Policies** tab (see [Library policies](library-policies.md)).

## System Logs

<!-- screenshot: admin-system-logs | System Logs page, chart of the last 30 days above, Successful sign-ins selected, a page of entries in the grid -->

### View sign-ins and other system logs

1. In the Control Panel, open **System Monitoring** > **System Logs**.
2. Choose the log in the first box:
    - **Successful sign-ins**: who signed in. Shows **Date/Time**, **User**, **Name** and **Email**.
    - **Failed sign-in attempts**: sign-ins that were refused. Shows **Date/Time**, **User**, **IP address**, **Host** and **Browser**.
    - **System errors**: errors the server recorded. Shows **Date/Time**, **Message** and **Source**.
    - **Notifications**: notifications the server recorded. Shows **Date/Time**, the **Problem** when a delivery failed, **User**, **Email**, **Path**, **Event** and **Delivery**.
    - **Information**, **Warnings**, **Upgrades** and **Server alerts**: what the server wrote, shown as one **Entry** column after the **Date/Time**.
    - **Maintenance**: shows **Date/Time**, **Activity** and **Entry**.
    - **infoRouter Connect calls**: shows **Date/Time**, **Operation**, **Path**, **Requested by** and **Status**. A failed call is shown in red.
3. Set the start and end dates. The page opens on the last 7 days.
4. To narrow the list, type in **Search logs…**.

The chart above the grid counts **Sign-ins**, **Failed sign-ins**, **Errors** and **Notifications** per day for the last 30 days. Click a day to show that day's entries in the grid; click one series of a day to show that log for that day.

If some days could not be loaded, the page says how many and that the list is incomplete. Click the refresh button to try again.

### See the details of an entry

Click an entry, or its date, to open **Log details**:

- A successful sign-in shows the **User name**, **User ID**, **Full name** and **Email**.
- A failed sign-in shows the **User name**, **IP address**, **Host name**, **Platform** and **Browser**.
- A system error shows the **Source**, the **Exception number**, the **Message**, the **Inner exception**, the **Help link** and **Data** when there are any, and the **Stack trace**. A **Platform** block shows the **App version**, **Database**, **Operating system**, **OS version** and **Language**. The copy button (**Copy error details**) copies them, to send to support.
- A notification shows the **Problem** when a delivery failed, then the **User name**, **User ID**, **Email**, **Event**, **Delivery** and **Path**.
- The other logs show the **Activity** and **Entry** (maintenance), the **Operation**, **Status**, **Server**, **Requested by** and **Priority** (infoRouter Connect calls), or the fields the server wrote.

!!! note "IP address: Not recorded"
    When the server wrote its own name where the caller's address belongs, the **IP address** shows **Not recorded**.

### Turn sign-in logging on or off

Sign-ins are logged only while these settings are on. You need the Administrator or Policy Manager role.

1. In the Control Panel, open **Settings** > **Application Parameters**.
2. Under **System behavior**, turn on or off:
    - **Log successful sign-ins**
    - **Log failed sign-ins**
3. Click **Save**.

Both are recommended on. With **Log failed sign-ins** off, failed sign-ins leave no record, so password guessing can't be spotted in the logs. See [Application settings](settings.md).

## See also

- [Library policies](library-policies.md)
- [Users and roles](users-and-roles.md)
- [Application settings](settings.md)
- [Logs and reports](../records/logs-and-reports.md)
