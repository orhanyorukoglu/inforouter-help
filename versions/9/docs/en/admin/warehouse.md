---
v9_status: reviewed
help_id: admin.warehouse
---

# Warehouse

The warehouse is the set of folders on disk where infoRouter keeps the document files themselves. There can be up to 100 of them, called warehouse paths. The **Warehouse** page in the Control Panel shows how much space the warehouse uses, how its documents are spread over the paths, and how much room is left on the drives that hold them.

The page only reports. Nothing on it can be changed.

To open it you need the **Administrator** or the **Audit Manager** role.

## Open the Warehouse page

1. Open the Control Panel.
2. In the sidebar, under **System Monitoring**, click **Warehouse**.

<!-- screenshot: admin-warehouse | Control Panel Warehouse page with the four summary cards, Disk status showing one drive, and the Warehouse paths table with several rows -->

The page reads the figures when it opens and keeps them for a minute. **Last updated** shows when they were read. Click the refresh button (the circular arrows) to read them again.

## Summary

The four cards at the top give the totals. A total the server doesn't report shows a dash (**—**), not zero:

| Card | What it shows |
|---|---|
| **Total storage** | The size of the whole warehouse. |
| **Documents** | The number of documents in the warehouse. |
| **Warehouse paths** | The number of storage locations. |
| **Disks** | The number of physical drives the warehouse uses. |

## Disk status

**Disk status** lists each drive the warehouse uses, with its volume name and drive type. For each drive you see:

- a bar showing how full the drive is,
- **Used**: the space in use, and its percentage of the drive,
- **Total**: the size of the drive,
- the free space, for example **120.50 GB free**.

When the server reports that a drive is running out of free space, the drive shows **Low space** and its bar turns red.

!!! warning "Act before a drive fills up"
    New documents and new versions can't be saved once a drive is full.

## Warehouse paths

**Warehouse paths** lists every storage location:

| Column | What it means |
|---|---|
| **ID** | The number of the warehouse path. |
| **Path** | The folder on disk. |
| **Drive** | The drive the folder is on. |
| **Size** | The space infoRouter's files take up in this folder. |
| **Documents** | The number of documents stored in this folder. |

Click a column heading to sort by it; click it again to reverse the order. Long paths can be folded away to give the other columns room: click the button beside **Path** (**Collapse column**), and click the folded column (**Show Path**) to bring it back.

## Low disk space warnings

Administrators also see the drives' state on the Control Panel's landing page, under **Next steps**:

- **Warehouse drives have room** when no drive is low.
- **Warehouse drive *name* is almost full**, or ***n* warehouse drives are almost full**, when the server reports a drive as low. Its **Check storage** button opens the Warehouse page.

While a drive is low, the Warehouse page also shows **Attention required** beside its title.

## See also

- [Control Panel overview](overview.md)
- [Recycle bin](recycle-bin.md)
- [Audit logs](audit-logs.md)
