---
v9_status: reviewed
help_id: integrations.overview
---

# Client add-ins and programs

Some infoRouter tools are not part of the Document Library. They are programs that run on your own computer and connect to infoRouter. Your infoRouter server keeps their installers, and you download them from the Document Library.

Which programs are offered depends on which installers are set up on your infoRouter server. An installation setting can also hide the list altogether.

## Download a program

1. In the menu bar above the document list, open **Tools** and choose **Client add-ins and programs**. The keyboard shortcut is **Alt+A** (**⌥A** on a Mac).
2. The **Client add-ins and programs** window lists every program your installation offers. Each one shows its name, a short description, and its version numbers where the server has them: **Setup** for the installation package and **DLL** for the program itself. The two are versioned separately, so they need not match.
3. Click **Download** beside the program you want.
4. Your browser saves a ZIP file named after the program. Unpack it and run the installer on your computer.
5. Click **Close** when you are done.

<!-- screenshot: client-addins | The Client add-ins and programs window with two or three programs listed, each with its description, version line and Download button -->

You can download one program at a time. Everyone who can open the window sees the same list: it shows what the installation has, not what you are allowed to use.

!!! note "Not on phones"
    **Client add-ins and programs** is not offered when you use the Document Library on a phone. The programs are for desktop computers.

## If something goes wrong

- **The menu item is missing.** Your administrator has chosen not to show add-ins in the Document Library, or you are using a phone.
- **This installation offers no client add-ins.** No installers are set up on the server. Ask your administrator.
- **A download fails.** The reason is shown under the program's name, and the window stays open so you can try again or pick another program. If the server gives no reason, the message reads that infoRouter has no installer to send for that program. Tell your administrator: the installer is missing or set up incorrectly on the server.

## Other ways infoRouter works with your tools

These need no download:

- [Editing documents in Microsoft Office](editing-in-office.md): open Word, Excel, PowerPoint and Visio documents straight from the Document Library.
- [Custom menus](custom-menus.md): entries your organization adds to the **Integrations** menu.
- [infoRouter Connect](inforouter-connect.md): AI summaries, keywords, text recognition and data extraction, where licensed.
- [infoRouter Mailroom](inforouter-mailroom.md): collects email from mailboxes into infoRouter folders. It runs on its own server and is set up by an administrator.
