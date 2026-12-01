---
v9_status: reviewed
help_id: records.archive-libraries
---

# Archive libraries

An archive library holds content that is finished but must be kept, such as closed projects, past years and superseded records. In version 9 you archive a whole library. Its documents and folders stay where they are and can still be read. Nothing in it can be changed or checked out, and normal searches leave it out.

You can undo archiving. Unarchive the library and it becomes active again.

!!! note "Libraries only"
    Version 9 has no command to archive a single document or folder. To keep individual documents unchanged, see [Cutoff](cutoff.md) and [Retention schedules](retention.md).

## Who can archive a library

You archive and unarchive libraries in the Control Panel, on the **Libraries** page. Only administrators can do it: the system administrator and members of the **Administrators** group. Other users, library managers included, don't get the **Archive** command.

## Archive a library

Everything in the library must be checked in first. infoRouter refuses to archive a library while any document in it is checked out.

1. In the Control Panel, open **Libraries**.
2. Open the menu on the library's row and choose **Archive**.
3. The **Archive library** window explains what happens: "Read-only: nothing in it can be changed or checked out, and it is left out of normal searches". If documents are still checked out, it tells you how many.
4. Click **Archive**.

You can also archive a library from its **Edit library** window: turn on **Archive** and save. The **Create library** window has the same **Archive** switch, so a new library can start out as an archive.

<!-- screenshot: archive-library-confirm | Control Panel, Libraries page, the Archive library confirmation open for a demo library -->

## Unarchive a library

1. In the Control Panel, open **Libraries**. To find archive libraries quickly, set the filter to **Archived only**.
2. Open the menu on the library's row and choose **Unarchive**.
3. The **Unarchive library** window says the library "will become active and accessible again". Click **Unarchive**.

You can also open **Edit library**, turn off **Archive** and save.

## How an archive library looks in the Document Library

- **A different colour.** In the library list, an archive library's icon has its own colour, so you can tell it from regular and public libraries. In the Control Panel its row has an **Archived** tag.
- **No check-out.** **Check out** is unavailable for its documents. Hover over it to see why: "Documents in archive libraries cannot be checked out." Opening a document in Word, Excel or PowerPoint for editing isn't offered either, because that needs a check-out.
- **The folder's rules say so.** Click the info button beside the open folder's name (**What you can do in this folder**). Under **Folder rules**, **Checking documents out** is shown as not allowed, and **Checking documents in** is crossed out because there is nothing to check in. Both rows carry the note **Overridden by archive library**, whatever the folder's own rules say.

<!-- screenshot: archive-folder-rules | Document Library, the "What you can do in this folder" panel for a folder in an archive library, Folder rules with the two check-out rows marked Overridden by archive library -->

## Searching archive libraries

Searches leave archive libraries out unless you ask for them. In [Advanced search](../search/advanced-search.md), set **Search scope**:

| Search scope | What it searches |
|---|---|
| **Online only** | Active libraries only. This is the default. |
| **All documents** | Active and archive libraries. |
| **Archive only** | Archive libraries only. |

## Show archives

Your profile has a **Show archives** preference. To change it, click your name in the top bar and choose **My profile**. On the **Profile** tab, click **Edit**, set **Show archives** under **Preferences**, and click **Save**. See [Profile and settings](../my-work/profile-and-settings.md).

## See also

- [Checking documents out and in](../documents/check-out-and-check-in.md)
- [Managing libraries](../admin/libraries.md)
- [Records management overview](overview.md)
- [Retention schedules](retention.md)
