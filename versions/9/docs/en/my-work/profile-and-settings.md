---
v9_status: reviewed
help_id: my-work.profile-and-settings
---

# Your profile and settings

Your profile holds your account details, your preferences for notifications and e-mail, and your memberships. You can also change your password there. **Settings** holds a few switches that apply to this browser only.

Both are in the user menu: click your name at the right of the top bar. Guests have neither.

## Open your profile

1. Click your name at the right of the top bar.
2. Choose **My profile**.

The **User properties** window opens. It is named for you and shows your username and e-mail address under your name. The sections are listed on the left:

- **Profile**: your account details and preferences.
- **Change password**
- **Global groups**
- **Library memberships**
- **User groups**
- **Task redirection**, when your installation has the Workflow module.
- **Mapped drives**, when your installation allows editing over WebDAV.

Click the refresh button at the top, beside the help and close buttons, to read your profile from the server again, for example after an administrator has changed it.

<!-- screenshot: profile-dialog | The User properties window on the Profile section, not in edit mode, with the section list on the left and Preferences visible -->

## Your account details

The **Profile** section shows:

| Field | What it means |
|---|---|
| **Username** | The name you sign in with. It cannot be changed here. |
| **User ID** | Your account's number in infoRouter. |
| **First name**, **Last name** | Your name as others see it. |
| **Email** | Your e-mail address. A password reset is sent here. |
| **Mobile number** | Your mobile phone number, or **—** if none is set. |
| **Library** | The library your account belongs to, or **Global user** if it belongs to none. |
| **Authentication** | Who checks your password: **infoRouter**, or the directory your organization signs you in with. |
| **Account status** | **Active** or **Disabled**. |
| **User type** | **Author**, **Read-only user** or **Not specified**, as set on your account. |
| **Last sign-in** | When you last signed in. |
| **Last password change** | When your password was last changed. |

## Change your name, e-mail address, mobile number or preferences

1. In the **Profile** section, click **Edit**.
2. Change **First name**, **Last name**, **Email**, **Mobile number** or any of the preferences below.
3. Click **Save**.

Enter the mobile number in international form: **+**, the country code and the number, for example +15551234567. Spaces are left out. Clear the field to remove the number.

If you change your e-mail address and your account uses an infoRouter password, a **Current password** field appears. Enter your password: a new e-mail address is where a password reset is sent, so infoRouter asks for it. **Save** stays unavailable until you do.

If infoRouter refuses a change, its reason is shown beside **Save** and your edits stay in the form. Click **Cancel** to leave without saving. If you try to close the window with unsaved changes, infoRouter asks whether to keep editing or discard them.

The other fields are managed by your administrator.

## Preferences

The **Preferences** part of the **Profile** section:

| Preference | What it does |
|---|---|
| **Language** | The language set for your account. Shows **Default** when none is set. |
| **Default portal** | The portal set for your account. Shows **None** when none is set. |
| **Show archives** | Whether archived items are shown to you. |
| **Show hidden items** | Whether hidden items are shown to you. |
| **Notification type** | How often infoRouter sends you notification e-mails: **Instant**, **Daily**, **Weekly**, or **None** for no notification e-mails. |
| **Email format** | **HTML** or **Text** e-mail. |
| **Attach documents to email** | Whether notification e-mails include the document itself. |

To change them, click **Edit**, as above.

## Change your password

1. In the **User properties** window, choose **Change password**.
2. Enter your **Current password**.
3. Enter the **New password**, and again in **Confirm password**. The eye button beside each field shows what you typed.
4. Click **Change password**.

Above the button, **A new password needs:** lists your installation's password rules, and a line says whether your password expires and after how many days. A rule your new password does not meet yet is shown in red. The button is available once all three fields are filled in, the new passwords match and the rules are met. infoRouter still checks the list of commonly used passwords when you click. If they don't, **Passwords do not match** is shown. If infoRouter refuses the new password, its reason is shown under the button.

!!! warning "Other sessions are signed out"
    The window you are working in stays signed in. Everywhere else you are signed out: other browsers and devices, mounted drives (connect them again; a drive link made before stops working) and Office editing. Save and close documents open in Office first.

## Your memberships

These three sections are for reading only. Your administrator manages them.

- **Global groups**: the global groups you belong to.
- **Library memberships**: the libraries you have access to, with their count. A library can carry the tags **Archive**, **Hidden** or **Guest access**.
- **User groups**: the groups you belong to inside a library, each with its library's name under it.

## Task redirection

While you are away, you can send your new tasks to someone else. **Task redirection** is shown when your installation has the Workflow module. You can also open it with the **Task redirection** button on the **Tasks** page, or by clicking the redirection notice on **Home**.

The section shows who your tasks go to now, with the dates and a status (**Scheduled**, **Active** or **Ended**), and, under **Tasks redirected to you**, the people whose tasks come to you.

To set or change your redirection:

1. Click **Set redirection**, or **Edit** when one is set.
2. Under **Redirect tasks to**, click **Choose** (or **Change**) and pick the person in the user picker.
3. Enter the **Start date** and the **End date**. The end date is required and must be after the start date.
4. Click **Save**.

If you pick someone else for a redirection that is already set, the tasks already redirected follow the new person too. When your administrator has turned rerouting off, they stay with the person they went to, and only new tasks go to the new person; the section says so before you save.

To end your redirection, click **Edit**, then **Remove**, and confirm with **Remove**. Your new tasks come to you again.

If infoRouter refuses a change, for example because the person you picked is redirecting their own tasks in the same period, it says why.

## Mapped drives

**Mapped drives** lists the drives you have mapped in Windows File Explorer to reach your infoRouter documents. Each one shows its address, when it started, when it was last used, when it expires and the network address it was started from. **Fixed date** beside the expiry means the drive was given an end date of its own; otherwise it expires a set number of days after it was last used.

To cut a drive off, for example one mapped on a computer you no longer use, click **End session** and confirm with **End session**. That drive stops working at once. Use the refresh button to read the list again.

You see only your own drives. Documents you open in Office from the document library are not listed here.

## Settings

Click your name at the right of the top bar and choose **Settings**. Your installation may leave it out.

The **General** tab has one switch, under **Search**:

- **Show XML preview before search**: shows the search that infoRouter builds, in its XML form, before each advanced search or tasks filter runs. It is meant for troubleshooting.

Settings are kept in this browser. Click **Done** to close the window.

Some installations show more tabs in **Settings** (**Current Folder**, **Catalog**, **Messages**, **Network**, **Server**, **User**, **Connect**, **Licence**). They are diagnostic tools for troubleshooting and are not described here. They are not shown on a phone.

## See also

- [Signing in](../get-started/signing-in.md)
- [Subscriptions](../notifications/subscriptions.md)
- [Advanced search](../search/advanced-search.md)
- [Library members](../library/members.md)
