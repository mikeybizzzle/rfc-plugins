# Canyon Clash for RfC leaders

Send your Last Z squad screenshots, team number, date and Apocalypse Time. Get a ready-to-paste alliance mail and an assignment graphic for each team, plus one **How We Win** graphic for everyone.

New here? Start with the [leader guide](https://rfc-hero-creator.vercel.app/canyon-clash).

[ChatGPT setup](#install-in-chatgpt) · [Shared workspace](#shared-chatgpt-workspace) · [Claude setup](#install-it-in-claude-once-on-a-computer) · [Release an update](#release-an-update)

## Install in ChatGPT

On a computer, open **Codex in the ChatGPT desktop app** and start a local chat. Paste this once.

```text
Install canyon-clash@rfc-plugins from the Git marketplace https://github.com/mikeybizzzle/rfc-plugins.git on branch main. Use the Codex plugin marketplace commands. Keep it linked to Git for updates. If it is already installed from this source, refresh it. Verify that it is enabled and report the version. Do not create a separate plugin copy.
```

Prefer menus? If your desktop app offers **Plugins → Add → Add a marketplace**, paste `https://github.com/mikeybizzzle/rfc-plugins` as the source. Leave the path empty, use branch `main` and install **Canyon Clash** under **RfC plugins**.

**Try it** in a new local chat. Ask “Show me how to fill the Canyon Clash squads.” Or attach the squad screenshots and write “Team 1, Friday, Jan 1 at 18:00 Apocalypse Time. Make the mail and images.” The image generator needs Python 3, Playwright and Chromium or Chrome.

**Updates** come from `main`. Supported Codex clients check the Git marketplace in the background on startup. Reopen the app and start a fresh chat to use new files. The timing depends on the client and network. A local install stays on that computer. A ZIP import is a separate copy with no Git updates.

<details>
<summary>Terminal installation and troubleshooting</summary>

With Git and a current Codex CLI installed, run these once.

```sh
codex plugin marketplace add https://github.com/mikeybizzzle/rfc-plugins.git --ref main
codex plugin add canyon-clash@rfc-plugins
```

If an update is missing, check the marketplace source, refresh it and check the installed version.

```sh
codex plugin marketplace list
codex plugin marketplace upgrade rfc-plugins
codex plugin list --marketplace rfc-plugins --json
```

Compare the version with [plugin.json](plugins/canyon-clash/plugin.json). If you have an older standalone skill, select the plugin from **RfC plugins** when testing.

</details>

## Shared ChatGPT workspace

For a group in the same managed workspace, one admin can enable daily sync for everyone with access.

1. Open [Admin Console](https://admin.openai.com/), select the workspace and go to **Plugins → Add → Import marketplace**.
2. Enter `https://github.com/mikeybizzzle/rfc-plugins` in **Source**. Leave **Path** blank and use **main** for the branch.
3. Import, authorize GitHub and confirm daily sync is enabled under **Marketplaces**.
4. Check the sync report and make **Canyon Clash** available to the leaders. They can install it from their workspace directory.

Keep the importing admin's GitHub connection active. For an urgent change the admin can choose **Sync now**. This imports the whole marketplace, including future entries. Only use a source you trust.

[OpenAI marketplace instructions](https://developers.openai.com/plugins/build/plugins) · [Workspace sync instructions](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github)

## Install it in Claude (once, on a computer)

1. Sign in at [claude.ai](https://claude.ai). In Settings, then Capabilities, turn on "Code execution and file creation." Some accounts call it "Create and edit files."
2. Go to [claude.ai/plugins](https://claude.ai/plugins). Select **Add**, then **Add marketplace**.
3. Paste `https://github.com/mikeybizzzle/rfc-plugins` and add it.
4. Open the menu next to rfc-plugins and make sure **Sync automatically** is on. This is how you get updates.
5. Find **canyon-clash** in the list and add it.
6. If you installed the old `canyon-clash-weekly.skill` file, delete that one so you don't have two.

After that it works in the Claude app on your phone too. Start a new chat, type `/canyon` and pick canyon-clash-weekly.

To get a change right away, open the same menu and select **Check for updates**.

## Release an update

Edit the shared [skill](plugins/canyon-clash/skills/canyon-clash-weekly) for changes to the workflow, names, mail or graphics. For changes to the ChatGPT listing, edit [plugin.json](plugins/canyon-clash/plugin.json). Follow the [test checklist](CLAUDE.md) before publishing.

From the repository root, choose a higher version. For example, after 1.2.0 run the following for a patch.

```sh
python3 tools/release.py 1.2.1
python3 tools/release.py
```

Commit the changes and all three manifests together and merge to `main`. Keep the marketplace, plugin and skill names unchanged so existing installs follow the release. Keep screenshots and generated plans out of this public repository.
