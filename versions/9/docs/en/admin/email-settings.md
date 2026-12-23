---
v9_status: reviewed
help_id: admin.email-settings
---

# Email settings

infoRouter sends email for notifications, for documents that users send from the Document Library, and for server alerts. Two pages in the Control Panel set this up, both under **Settings** in the sidebar:

- **Mail Server**: the SMTP server infoRouter sends its email through, and who it comes from.
- **Email Notifications**: what infoRouter emails people about, and how those emails look.

!!! note "Who can use these pages"
    **Mail Server** is for system administrators only. **Email Notifications** is for system administrators and Policy Managers.

Both pages work like the other settings pages: the form is always editable. When you change something, a bar at the bottom of the page counts your changes, for example **2 unsaved changes**. Click **Save** to store them or **Discard** to go back to the saved values. If you try to leave the page with unsaved changes, infoRouter asks first. Click the refresh button to load the settings again.

## Mail Server

Set the mail server first. Until it is set, infoRouter shows **No SMTP server is set.** and keeps email queued, unsent.

<!-- screenshot: admin-mail-server | Control Panel, Settings > Mail Server, with the SMTP server, Sign-in and Addresses cards filled in with demo values -->

### SMTP server

| Setting | What it does |
|---|---|
| **Server** | The host name or IP address of the SMTP server. Required. |
| **Port** | 25, 587 (STARTTLS) or 465 (TLS from the start). A number from 1 to 65535. |
| **Timeout (seconds)** | How long infoRouter waits for the server. From 1 to 600. |
| **Require encryption** | On: TLS from the start on port 465, STARTTLS on any other port. Off: STARTTLS when the server offers it. |

### Sign-in

The account infoRouter signs in to the SMTP server with.

| Setting | What it does |
|---|---|
| **User name** | Optional. Leave it empty if the server does not need a sign-in: infoRouter then doesn't sign in. |
| **Password** | Only used with a user name. infoRouter never shows the saved password. While one is saved, leave the box empty to keep it. |

If you clear the user name of an account that has a saved password and save, infoRouter stops signing in and the saved password is cleared.

The saved password belongs to the saved server, port and user name. If you change any of the three, you must type the password again before you can save.

### Addresses

| Setting | What it does |
|---|---|
| **System email address** | infoRouter's email comes from this address. Required. |
| **Technical contact** | Optional. Receives the technical status reports and the server alerts. Leave it empty to send them to nobody. |

### Save and test the connection

1. Change the settings.
2. Click **Save**.

infoRouter checks each field first and shows a problem under its field, for example **Port is a number from 1 to 65535.** **Save** stays unavailable until you fix the highlighted fields.

After saving, infoRouter signs in to the mail server to test the settings. It sends no email. The result appears at the top of the page:

- **Settings saved, and the mail server accepted the connection.**
- **Settings saved, but the mail server didn't accept the connection.** The settings are stored and in use. The mail server's reason is shown below. Check the settings, then save again.

If the settings file on the server can't be read, the page says **The SMTP settings file couldn't be read. Email can't be sent until the settings are saved again.**, followed by the server's reason. Save the settings again to fix it.

## Email Notifications

<!-- screenshot: admin-email-notifications | Control Panel, Settings > Email Notifications, all four cards visible -->

### Notifications

| Setting | What it does |
|---|---|
| **Subscription notifications** | Send email alerts when subscribed documents change. See [Subscriptions](../notifications/subscriptions.md). |
| **Notify on drag & drop** | Send notifications when documents are saved through a mapped network drive (WebDAV). |
| **Timezone** | The time zone of the times shown in notification emails: **GMT / UTC** or **Server local time**. |

### Email attachments

| Setting | What it does |
|---|---|
| **Allow email attachments** | Permit file attachments in outbound emails. |
| **Attachment size limit** | The maximum size of an email attachment, in bytes. 0 means unlimited. |
| **Allow partial uploads** | Used by the Outlook add-in only. |
| **Truncate long email fields** | Trim oversized email header fields automatically. |

### Send to email

These settings control how users email documents from infoRouter.

| Setting | What it does |
|---|---|
| **Enable send to email** | Allow users to email documents directly from infoRouter. |
| **Allow attachments** | Permit attaching documents to these emails. |
| **Display user list** | Show a user picker when users write these emails. |
| **Send from the user's own address** | Use the signed-in user's address as the From address. |
| **CC log address** | An address that always gets a copy, for an audit trail. Leave it empty for none. |

### Other

| Setting | What it does |
|---|---|
| **Fax queue path** | Kept from earlier versions. infoRouter does not use it. |

When you save, the page confirms with **Email settings saved**.

## See also

- [Notifications](../notifications/overview.md)
- [Subscriptions](../notifications/subscriptions.md)
- [Application settings](settings.md)
- [infoRouter Mailroom](../integrations/inforouter-mailroom.md)
