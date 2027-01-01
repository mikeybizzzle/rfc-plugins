# RfC plugins for Claude and ChatGPT

One plugin for RfC leaders: **canyon-clash**. Send it screenshots of your Canyon Clash squads and it makes the mail and images for each team.

New here? Start with the [leader guide](https://rfc-hero-creator.vercel.app/canyon-clash).

## Install it in Claude (once, on a computer)

1. Sign in at [claude.ai](https://claude.ai). In Settings, then Capabilities, turn on "Code execution and file creation." Some accounts call it "Create and edit files."
2. Go to [claude.ai/plugins](https://claude.ai/plugins). Select **Add**, then **Add marketplace**.
3. Paste `https://github.com/mikeybizzzle/rfc-plugins` and add it.
4. Open the menu next to rfc-plugins and make sure **Sync automatically** is on. This is how you get updates.
5. Find **canyon-clash** in the list and add it.
6. If you installed the old `canyon-clash-weekly.skill` file, delete that one so you don't have two.

After that it works in the Claude app on your phone too. Start a new chat, type `/canyon` and pick canyon-clash-weekly.

To get a change right away, open the same menu and select **Check for updates**.

## Install it in ChatGPT (once, on a computer)

You need the ChatGPT desktop app for Mac or Windows. The ChatGPT website and phone app cannot add a plugin from a GitHub link.

1. In the desktop app, open **Plugins**. Select **Add**, then **Add a marketplace**.
2. Paste `https://github.com/mikeybizzzle/rfc-plugins` as the **Source**. Leave the other boxes empty and add it.
3. Find **canyon-clash** under **RfC plugins** and install it.
4. Start a new chat in **Codex** or **Work** mode. Share your squad screenshots and ask for the Canyon Clash mail and images.

Or switch to **Codex** mode, start a new chat and paste this. Approve the commands if it asks:

```
Install the canyon-clash plugin from the plugin marketplace mikeybizzzle/rfc-plugins.
```

If you use Codex in a terminal:

```
codex plugin marketplace add mikeybizzzle/rfc-plugins
codex plugin add canyon-clash@rfc-plugins
```

The images are drawn by a Python script that needs Playwright and Chrome or Chromium. If ChatGPT says something is missing, let it install it.

## Update it

Ask Claude to make the change in this repo, or edit the files under `plugins/canyon-clash/skills/canyon-clash-weekly`. Raise the version number in both `plugins/canyon-clash/.claude-plugin/plugin.json` and `plugins/canyon-clash/.codex-plugin/plugin.json` every time, and keep them the same. Changes go out from the `main` branch.
