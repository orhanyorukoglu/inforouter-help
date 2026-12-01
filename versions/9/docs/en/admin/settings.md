---
v9_status: reviewed
help_id: admin.settings
---

# Application parameters

The **Application Parameters** page holds infoRouter's general settings: sign-in logging, upload limits, which features are on, recycle bin clean-up, search paging, business days and zip downloads. It also shows a few read-only facts about the installation.

!!! note "Who can use this page"
    System administrators and Policy Managers. Open it from **Settings** > **Application Parameters** in the Control Panel sidebar.

Other settings have their own pages under **Settings**: password rules and sign-in methods (see [Authentication](authentication.md)), and email (see [Email settings](email-settings.md)).

## Change and save settings

The form is always editable. When you change something, a bar at the bottom of the page counts your changes, for example **2 unsaved changes**.

- Click **Save** to store them. Saved changes take effect immediately; no cache flush or restart is needed.
- Click **Discard** to go back to the saved values.
- If a number is out of range, **Save** stays disabled with **Fix the highlighted fields first.**
- If you try to leave the page with unsaved changes, infoRouter asks first.

Click the refresh button to load the settings again.

<!-- screenshot: admin-application-parameters | Control Panel, Settings > Application Parameters, top of the page showing the System behavior and Upload settings cards with demo values -->

## System behavior

Sign-in logging and security behavior.

| Setting | What it does |
|---|---|
| **Log successful sign-ins** | Records every successful sign-in in the audit log. Recommended: on. |
| **Log failed sign-ins** | Records every failed sign-in in the audit log. Recommended: on. When it is off, failed sign-ins leave no record, so password guessing can't be spotted in the logs. |
| **Sign-in delay** | A pause before infoRouter answers a failed sign-in, in milliseconds (0 to 2000), to slow down password guessing. Successful sign-ins are never delayed. Recommended: 500 to 1000. |
| **Library managers edit policy** | Lets library managers view and edit the policies of the libraries they manage (who may do what, and what is logged). When off, they can't see them either. The password policy is not affected. See [Library policies](library-policies.md). |

!!! note "Sign-in delay is in milliseconds"
    Earlier versions asked for seconds here. If the saved value is between 1 and 99, the page warns that it is too short to slow anyone down and was probably meant as seconds. The most allowed is 2000 ms (2 seconds).

## Upload settings

How large a document may be and how uploads are sent.

| Setting | What it does |
|---|---|
| **Maximum document size** | The largest document anyone but an administrator can add, in MB, from 1 MB to 1 GB. Administrators are not limited. |
| **Upload timeout** | How long the page waits for an upload before giving up, in seconds (60 to 36000). |
| **Upload chunk size** | Large files are uploaded in pieces of this size, in KB, from 256 KB to 32 MB. |

## Application features

Turn application features on or off.

| Setting | What it does |
|---|---|
| **WebDAV access** | Turns WebDAV protocol support on or off. |
| **Ownership transfer** | Lets users transfer ownership of documents and folders. See [Changing the owner](../documents/changing-owner.md). |
| **Display add-ins** | Lets users download optional add-ins, such as the infoRouter Client Application and the Word add-in, from **Tools** > **Add-ins**. |
| **Reroute redirected tasks** | Lets an existing task redirection be pointed at another user, including by the user the tasks are redirected to. Setting and removing a redirection are not affected. |
| **Send usage report** | Sends a daily status report to crm.inforouter.com: the licensed company, machine name, version, operating system, database type and name, and counts of documents, folders, libraries, users and workflows. No document content or user names are sent. |
| **Inherit property sets** | A new folder, and a document added to a folder, take the parent folder's property sets with them. |
| **Folder panel limit** | The most items under one folder the folders panel lists, from 1 to 100,000. A folder holding more cannot be opened in the folders panel. |
| **Maintenance runs every** | Minutes between runs of the maintenance job (queued email, scheduled jobs, recycle bin purging), from 1 to 60. |
| **Keep error logs for** | Days the error logs are kept, from 0 to 3,650. 0 keeps them forever. |

## Recycle bin

A deleted item first goes to the recycle bin of the user who deleted it. Two periods, both in months (0 to 36), move it on to the system recycle bin and then delete it permanently from there. See [Recycle bin](recycle-bin.md).

| Setting | What it does |
|---|---|
| **Move from users' recycle bins after** | Items stay in the recycle bin of the user who deleted them for this long, then move to the system recycle bin, so deleted items don't pile up in individual recycle bins. **0** leaves them in the user's recycle bin. |
| **Delete permanently from the system recycle bin after** | Items in the system recycle bin are permanently deleted after this long and can't be restored. **0** keeps them until an administrator deletes them. |

!!! warning "A shorter period deletes items sooner"
    If you shorten **Delete permanently from the system recycle bin after**, or set it for the first time, items older than the new period are permanently deleted at the next clean-up once you save. They can't be restored.

Earlier versions asked for these periods in days. If a saved value is over 36, the page says it was probably meant as days and asks you to enter 0 to 36 months and save.

## Search & dates

| Setting | What it does |
|---|---|
| **Search results page size** | How many results a search shows per page, from 10 to 500. |
| **Minimum year in date controls** | The earliest year date controls offer, from 1900 to 2100. |

## Business days & holidays

Used for business-day calculations in workflows and due dates.

- **Working days**: tick the days of the week that are working days (**Mon** to **Sun**).
- **Holiday list**: holidays when workflow deadlines are paused. Enter one per line, the date first, then optionally `|` and a description. A date in the year 2000 repeats every year, for example `2000-12-25`:

```text
2026-01-01 | New Year's Day
2026-04-23
```

## Zip downloads

Zip download behavior for multi-file downloads.

| Setting | What it does |
|---|---|
| **Enable zip downloads** | Lets users download several files as one ZIP archive. The two limits below appear when this is on. |
| **Maximum total size (MB)** | The largest total size of the files in one ZIP download. |
| **Maximum file count** | The most files in one ZIP download. |

See [Downloading documents](../documents/downloading.md).

## System information

A read-only card shows how the installation is set up. These values can't be changed on this page.

| Item | What it shows |
|---|---|
| **Application URL** | The address infoRouter runs at. |
| **System Email** | The address system email comes from. |
| **File Upload Limit** | The same value as **Maximum document size**. If none is set, **75 MB (default)**. |
| **Full-Text Indexing** | **Enabled** or **Disabled**. |

The **Email & notifications** card beside it links to the email notification settings: click **Open email notifications**. See [Email settings](email-settings.md).

## See also

- [Email settings](email-settings.md)
- [Authentication](authentication.md)
- [Recycle bin](recycle-bin.md)
- [Library policies](library-policies.md)
- [Administration overview](overview.md)
