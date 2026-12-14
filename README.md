# SOLIDWORKS PDM Connector

PDMShell supports MCP with Claude and ChatGPT. Administrators can download PDMShell from [pdmshell.com](https://pdmshell.com/); deploy the vault add-in for Explorer users.

An Odoo 19 companion and app listing for the PDMShell Odoo connector for
SOLIDWORKS PDM Professional. Synchronization runs in PDMShell on Windows.
This module supplies setup guidance and shortcuts to Odoo products and BOMs.

## Install the optional Odoo companion

Copy `pdmshell_bridge` into an Odoo addons directory, restart Odoo, enable
developer mode and update the Apps list. Install **SOLIDWORKS PDM Connector**.
This companion is optional for PDMShell synchronization. The module depends on Manufacturing and exposes its menu to Manufacturing users; this is not a blanket access requirement for PDMShell users.

An administrator installs PDMShell on their Windows machine using the [installation guide](https://pdmshell.com/src/howtoinstall.html). Deploy the PDMShell vault add-in for all Explorer users; they do not need the desktop application.
Log in to your vault and configure Odoo under Settings -> Connectors.
See the [connector guide](https://pdmshell.com/src/ODOO.html).

## Add the vault script

1. **Open the script library.** On the administrator's machine, log in to your vault in PDMShell, then click Download PDMShell.com scripts.
2. **Find the Odoo template.** The script library lists available templates. Find Odoo / Sync (vault script), or use Search.
3. **Use the template.** Select Odoo / Sync (vault script) and click Use template. This opens a new script with its configuration for you to review and save.
4. **Review the imported workflow.** The editor opens the Synchronize with Odoo action and its script settings. Review these before saving the vault script.
5. **Name and enable the script.** Under Script settings -> General, choose a meaningful script name and select Enable this script. The sample name ends in "Sync 2"; your name may differ.
6. **Add the Explorer menu.** Under Triggers, enable Show in the PDM menu. Use the template's menu path for Odoo -> Sync. This is separate from the script name.
7. **Set access.** Under Access, select the permitted users or groups for your vault. The screenshot shows no selections; configure access for your team before saving.
8. **Review synchronization parameters.** Select Synchronize with Odoo. Keep filePath as $localPath for the selected file, sync as all, direction as push, and preview checked. Set layout to your actual PDM BOM layout; the example uses BOM. Configure the Odoo connection and property mappings before running.
9. **Save and test with a file.** Save the vault script. To test in PDMShell, open the Run menu and choose Run (Browse to File(s)), or select an appropriate recent file. To run from PDM Explorer, restart Explorer to refresh the menu, select a vault file and choose Odoo -> Sync.
10. **Review before synchronizing.** The Odoo preview displays the selected assembly and eligible BOM children. Review checked rows, mapped values and the synchronization direction. Opening or refreshing the preview writes no changes. Click Sync to Odoo only when ready.

Once setup is complete, right-click a selected file in PDM Explorer and choose **Odoo -> Sync** to open the preview. The script must be enabled and access configured; restart Explorer if the menu has not refreshed.

## Requirements and scope

- Odoo companion: Odoo 19 on Odoo.sh or on-premise; Odoo Online installation unverified.
- Windows connector: Windows, SOLIDWORKS PDM Professional, PDMShell and
  Odoo 19+ with JSON-2 external API access.
- Push products, mapped properties, thumbnails and BOMs; pull mapped PDM variables.
- No CAD attachment export or import of Odoo BOM relationships.
- The Odoo companion does not store credentials or run synchronization.

## Local development

Run `docker compose up -d`, open http://localhost:8070 and create a test
database. Update the Apps list and install the module. Compose is for local
development only; its web port binds to localhost and its sample database
password must not be used in production. Stop with `docker compose down`.

## Listing and assets

The manifest and `static/description/index.html` define the Odoo Apps listing.
The Blue Byte Systems company mark is copied unchanged from the Help Center source (`images/bluebyte-mark.png`). Product images are copied unchanged from the PDMShell documentation source:

| Destination | Original under PDMShell/images |
| --- | --- |
| icon.png | Square150x150Logo.scale-400.png |
| preview_screenshot.png | odoo/preview-light.png |
| connection.png | odoo/connection.png |
| items-properties.png | odoo/items-properties.png |
| bom-defaults.png | odoo/bom-defaults.png |

Screenshots use sample data and show the Windows connector. The listing uses
an installation-support email link because Odoo restricts external download
links. Odoo Apps submission and marketplace acceptance are separate from publishing this repository.

## License and support

Free to use under [the companion license](pdmshell_bridge/LICENSE).
PDMShell and third-party software retain their respective terms.
Contact support@bluebytesystemsinc.zohodesk.com for assistance.



The ten `vault-script-*.png` walkthrough screenshots were supplied by Blue Byte Systems for this listing and show the current Use template workflow in a sandbox vault.

`vault-script-context-menu.png` is the supplied PDM Explorer screenshot showing the Odoo right-click submenu.
