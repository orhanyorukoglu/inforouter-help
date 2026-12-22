---
v9_status: reviewed
help_id: integrations.inforouter-mailroom
---

# infoRouter Mailroom

infoRouter Mailroom collects email from mailboxes and registers it in infoRouter folders. It replaces the E-mail Scanner of earlier versions, which read POP3 mailboxes only.

Mailroom is a Windows service on its own server. It checks each mailbox on a schedule, registers every new email with its attachments in an infoRouter folder, and only then moves, marks or deletes the message in the mailbox. You set it up in its own web page, not in the Document Library.

Mailroom reads these mailboxes:

- **Microsoft 365**
- **Outlook.com**
- **Gmail**
- **Other IMAP**
- **POP3**

!!! note "Who can use it"
    Only members of the infoRouter **[Administrators]** group can sign in to Mailroom.

## Open Mailroom

Open **http://127.0.0.1:8610** in a browser on the server where Mailroom is installed.

The first time, Mailroom asks which infoRouter server it works with:

1. Under **Connect to infoRouter**, enter the **infoRouter address**: the address people open infoRouter at. Some installations have no `/infoRouter` on the end.
2. Click **Check**. Mailroom shows the company name and version of the infoRouter server it found.
3. Click **Continue**, and sign in with your infoRouter user name and password.

After that, Mailroom only asks you to **Sign in**.

The menu along the top has four sections: **Home**, **Accounts**, **Activity** and **Settings**. Your user menu holds **About infoRouter**, **Dark theme** and **Sign out**.

## Add a mail account

A mail account is one mailbox that Mailroom watches.

1. Go to **Accounts** and click **Add account**.
2. Under **Mailbox**, choose the kind of mailbox.
3. Fill in the cards of the **Add mail account** page, described below.
4. Click **Test connection** to check the settings (see [Test the connection](#test-the-connection)).
5. Click **Save and enable** to start collecting mail, or **Save disabled** to keep the account switched off.

**Microsoft 365** and **Outlook.com** can only be chosen once the Microsoft app registration is saved under **Settings** (see [Microsoft app registration](#microsoft-app-registration)).

<!-- screenshot: mailroom-add-account | The Add mail account page for an Other IMAP mailbox, with the Mailbox and What to collect cards filled in -->

### 1. Mailbox

| Field | What it is |
|---|---|
| **Display name** | The name the account is listed under. |
| **Mailbox address** | The email address of the mailbox. |
| **Password** | The mailbox's password. For Gmail this is an **App password**: Google requires 2-Step Verification to create one. |
| **Mail server**, **Port**, **Encryption** | For **Other IMAP** and **POP3** only. **Encryption** is **Implicit TLS (SSL)**, **STARTTLS** or **None**. The port follows the encryption until you set one yourself. |

For Microsoft 365, Outlook.com and Gmail the server, port and encryption are fixed, so they are not asked.

A password you saved is not shown again. Leave its box blank to keep it.

**Microsoft 365** asks how the account **Signs in with**:

- **App-only (recommended)**. No person signs in, so it keeps working through password changes and staff leaving. The mailbox must be granted to the app once, in Exchange Online PowerShell. Mailroom shows the line to run for the address you entered, with a **Copy** button.
- **Microsoft sign-in**. Click **Sign in with Microsoft** and sign in as the mailbox in the Microsoft window that opens. Mailroom never sees the password. This sign-in lapses if the mailbox's password is reset or it is unused for 90 days. The account then shows **Needs sign-in**, and **Sign in again** on the account renews it.

**Outlook.com** always uses **Microsoft sign-in**.

If your browser blocks the Microsoft window, allow pop-ups for the Mailroom page and try again.

### 2. What to collect

| Field | What it does |
|---|---|
| **Read from folder** | The mailbox folder to collect from. The mailbox's own folders are listed once **Test connection** has opened it. Not asked for POP3, which has no folders. |
| **Check every** | How often to check the mailbox, in minutes. Leave it empty to follow the scanner's default. |
| **Collect mail received on or after** | Mail that arrived earlier is left in the mailbox untouched. You can go back up to 120 days. |
| **After a successful upload** | **Move to folder**, **Mark as read** or **Delete**. POP3 offers **Mark as read** and **Delete**. |
| **Move to** | With **Move to folder**: the mailbox folder to move registered email to. |
| **Move failures to** | Messages that could not be registered are moved here, and stay in the mailbox. |

Nothing is moved, marked or deleted in the mailbox until infoRouter has confirmed the upload. With **Delete**, no copy is left in the mailbox to go back to.

### 3. Rules

Rules decide which email is registered and where. See [Rules](#rules) below.

### 4. infoRouter destination

| Field | What it does |
|---|---|
| **Upload as user** and **Password** | The infoRouter user Mailroom registers email as. |
| **Target folder** | The infoRouter folder email is registered in. Click **Choose…** to pick it. You see the folders the upload user can register email in. |
| **Register attachments instead of the email** | Each attachment becomes a document of its own, described by the email's sender, recipients, date, subject and text. |
| **Leave emails with no attachments in the mailbox** | Shown with the option above. When on, an email with no attachments is not registered and stays untouched in the mailbox. When off, it is registered as an email. |

Without **Register attachments instead of the email**, each email is registered as an infoRouter email document (.email), with its attachments.

With it on, files of a type the folder does not allow are skipped, and an email with a skipped file is not deleted from the mailbox. If the account deletes email after upload, a body over 4,000 characters is shortened and the rest is lost.

#### Emails of the same conversation

When Mailroom registers a reply, it associates it with the earlier emails of the conversation that are already in infoRouter, as **Related**. The association shows on both emails. If the reply is registered first, the association is made once Mailroom registers the earlier email.

- The upload user needs the right to change the properties of the emails it registers, and only emails that user can read are found.
- Two replies to the same email are each associated with that email, not with each other.
- Emails that were added in another way than through Mailroom may not be found.
- Attachments registered instead of the email are not associated.

### 5. Workflows

When the target folder is chosen, you can send each registered email to a workflow of that library. Click **Show workflows** and choose one. **Remove** takes it off again. See [Workflows](../workflows/overview.md).

## Test the connection

**Test connection** signs in to the mailbox and to infoRouter with what is on the form. Nothing is saved, moved or registered. It reports each step:

- **Open mailbox**: signs in, and says how many messages are in the folder it reads from.
- **infoRouter sign-in**: signs in as the upload user, and shows the infoRouter server's company and version.
- **Target folder exists**: checks the target folder.

It also checks the folder of each rule that registers in a folder of its own.

Beside the button Mailroom says where the check stands, for example **Connection tested and verified**, or **Changed since the test — test again** once you edit a field the test depended on.

If a step fails when you click **Save and enable**, Mailroom asks **Save and enable anyway?** and quotes the problem. Click **Go back** to fix it first.

## Rules

Rules are tried from the top, and the first rule that matches decides what happens to an email.

**Only register what a rule lets in** decides what happens to email no rule decides:

- On: anything no rule lets in is left in the mailbox. Until there is a rule, nothing is registered. A new account starts with this on.
- Off: anything no rule decides is registered in the target folder.

To add a rule:

1. On the **Rules** card, click **Add rule**.
2. In the **Add rule** window, enter a **Name**.
3. Under **Conditions**, choose what to look at and how to compare. Click **Add condition** for more, and choose whether to **Match** **all of** or **any of** them.
4. Under **What this rule does**, choose:
    - **Register in the usual folder**: the target folder of the account.
    - **Register in a folder**: enter or **Browse…** to a **Folder** of its own.
    - **Leave in the mailbox**: nothing is registered, and the email is left exactly as it is: not moved, not marked read, not deleted.
5. Optionally enter **Keywords**, comma-separated, handed to infoRouter with the email.
6. Click **Done**, then save the account.

A condition looks at one of these:

| Field | Comparisons |
|---|---|
| **From** | **is**, **ends with** |
| **To or Cc** | **contains** |
| **Subject** | **contains**, **starts with** |
| **Attachment** | **has any**, **has a file of type** |
| **Bulk or automatic mail** | **is** |

Each comparison can be turned round, for example **is not**, **does not contain** or **has no file of type**.

An account can have up to 50 rules, and a rule up to 10 conditions.

Each rule has a switch to turn it off, and a menu with **Edit**, **Duplicate**, **Move up**, **Move down** and **Delete**. You can also drag a rule to reorder it, or use Alt with an arrow key.

Email a rule leaves in the mailbox is not touched. If you change, switch off or delete a rule, Mailroom looks again at the email the rules left behind: whatever no longer matches a rule that leaves it in the mailbox is registered on the next run.

### Preview the rules

Click **Preview these rules** to see what the next run would do under the rules on the form, saved or not. Mailroom reads the mailbox and lists the emails it would register, with **Received**, **From**, **Subject**, **Attachments** and the **Rule** that decided. Click an email to see which conditions held. Nothing is changed in the mailbox or in infoRouter.

If you change the rules after a preview, Mailroom says the results are from before your last change. Preview again.

## Manage accounts

**Accounts** lists every mail account with its **Provider**, **infoRouter target**, how often it checks (**Every**), its **Last run**, its **Status**, and an **On** switch.

- Use the **On** switch to turn an account on or off.
- From the account's menu, choose **Edit**, **Run now** or **Delete**.
- Click an account's status to see its details: the last run, the last failure, and when it runs next. **Show this account's emails** opens its emails in **Activity**.

If the last run registered far more email than the account usually does, its details say so. Check the account's rules.

Deleting an account stops Mailroom polling the mailbox and removes its saved passwords. What it registered, and when, is kept.

### Account statuses

| Status | Meaning |
|---|---|
| **Uploaded** | The last run registered email, shown with how many. |
| **Skipped** | The last run registered nothing and left email in the mailbox by rule. |
| **Nothing new** | The last run found nothing to do. |
| **Failed** | The last run could not register some email. |
| **Retrying** | A passing problem. Mailroom tries again by itself and shows when. |
| **Needs sign-in** | The mailbox refused the password or sign-in. |
| **Needs attention** | Something else stopped the account, such as a folder that is not there. |
| **Trying again** | An account that needed sign-in or attention is being tried again after you changed it. |
| **Disabled** | The account is switched off. |
| **Never run** | The account has not run yet. |

An account that **Needs sign-in** or **Needs attention** does not run again by itself, and **Run now** is turned off for it. Mailroom never repeats a refused sign-in, because that can lock the mailbox.

- **Needs sign-in**: open the account and enter the password again, or click **Sign in again** for a Microsoft sign-in. Saving without doing so changes nothing.
- **Needs attention**: open the account and change what it names. For some problems, such as a folder put back in infoRouter, switching the account off and on also tries it again. The account's menu says which applies.

## Activity

**Activity** lists the emails Mailroom has handled. Choose **All**, **Registered**, **Not registered**, **Skipped** or **Workflow problems**, and narrow the list by search text, time, kind, workflow or account. **Clear filters** removes them.

Each row shows **When**, **Email**, **Account**, **Registered in** and **Workflow**. For email that was not registered, the row shows infoRouter's or the mail server's own message.

## Home

**Home** shows how many emails were registered in total, today, and in the last 7 days, how many were not registered, a chart of the last 30 days, and the figures for each account. **Next steps** lists what needs you: a first mailbox to add, accounts that need sign-in or attention, and emails that could not be registered or sent to a workflow.

## Microsoft app registration

Microsoft 365 and Outlook.com mailboxes sign in through one app registration in your Microsoft Entra organization. Other mailboxes do not use it.

1. Go to **Settings**.
2. Follow **How to set it up in Entra** on that page to create the registration. Add the **Redirect address** that Mailroom shows; **Copy** copies it.
3. Enter the **Directory (tenant) ID**, **Application (client) ID** and **Client secret**.
4. Click **Save**.
5. Click **Check registration** to check what is saved.

The check cannot see whether personal accounts are allowed or whether the redirect address is registered. If either is wrong, Microsoft says so in the sign-in window.

## See also

- [Workflows](../workflows/overview.md)
- [Subscriptions](../notifications/subscriptions.md)
