# Hearts of Iron 4 - Single Country Focus Tree Generator

## About

This is a tool for Hearts of Iron 4 that allows generating modified versions of focus trees for each individual country in a playset. The console commands available affect all players, making it quite awkward for players who want to complete focuses at their own pace. Generic mods also rely on the same framework and so affect every country in the game.

The thumbnail of any created mods is the country flag overlaid on a 512x512 template (`template_vanilla` by default). This can of course be manually edited later, but reruns of the script will overwrite any changes so be sure to back them up. If the previous generated mod has a `remote_file_id` (Steam Workshop), that id is kept.

This tool analyses a playset and generates an individual mod for every country tailored to the version of the focus tree that will actually be loaded by the game. The advantages of this approach are:

- You don't need complex code to test or cheat faster focuses that only affect a chosen country
- Because the mod understands load order it will always generate a version compatible with the chosen playset, meaning if you alter the mods in the playset just running the tool will update the mods based on the new files. It also will add all mods that affect focus trees as dependencies using the same load order as the playset.
- Any time mods are updated in a way that changes the focus tree, causing a generated mod to overwrite the update, the issue can be resolved by simply re-running the script and, if uploaded to Steam Workshop or Paradox Mods,updating it there.

## Install

```
pip install -r requirements.txt
```

Run from the repository root:

```
python -m src
```

## Instructions for Use

### Easy Mode

Easy mode is **only** `python -m src` with no arguments. Any argument means complex mode.

With no arguments the script creates a single mod from the currently selected playset and the country in the most recent save, then adds that mod at the bottom of that playset. Start a new game, save and exit, run the script, then reopen the launcher.

### Complex Mode

Any command-line argument puts you in complex mode. Generated mods are written as local files and are **not** added to a playset unless you pass `--add-to-playlist`.

The script can also be configured with `options.yaml` (recommended for compatibility across platforms). Priority is CLI argument, then options.yml, then the software defaults. The options available are:

| Option | Description | Default |
| --- | --- | --- |
| `--country-tags` | Comma-separated country tag(s) of the countries you would like to update. Also supports a single country. | Country in the most recent continue-game save |
| `--all-countries` | Creates/Updates mods for every country that has a loaded focus tree. Providing this argument means `--country-tags` is ignored. | Off |
| `--save-game-location` | Overwrite the default save game location for the game. The save game location is only used by quick mode. | `Documents/Paradox Interactive/Hearts of Iron IV/save games` |
| `--playset` | The name of the playset to base the changes on. | Currently selected playset in the launcher |
| `--add-to-playlist` | Add generated mods to this playset. Complex mode does not add anything unless you pass this. Beware using it with `--all-countries`. | Off |
| `--no-add-to-playlist` | Do not add generated mods to a playset (overrides `add_to_playlist`). | Off |
| `--focus-time` | HOI4 focus `cost` (weeks) written to all selected focuses. The default of `0` completes a focus at the start of the next in-game day. | `0` |
| `--thumbnail` | Path to one 512x512 image. That same image is written as `thumbnail.png` for every country tag generated in this run. When set, `--thumbnail-template` and `--country-flag` are ignored. | Off |
| `--thumbnail-template` | Bundled template name or a path to a 512x512 PNG. The in-game flag is overlaid in the blank centre slot. Names: `vanilla` → `template_vanilla` (default), `owb` → `template_owb`. Ignored if `--thumbnail` is set. | `vanilla` |
| `--country-flag` | Path to one flag image used for every country in this run. Must match HOI4 flag aspect (`82:52`); it is scaled to fill the template slot. Ignored if `--thumbnail` is set. | Each country's `gfx/flags` image |

Commented defaults for every option also live in `options.yaml`. YAML keys use underscores (`country_tags`, `focus_time`, ...).

Generated mod titles can include a prefix from `mod_name_alias.yaml`. Keys are the last-editor display name (the mod that supplied the winning focus tree). Old World Blues is shipped as `OWB`, so NCR becomes `OWB New California Republic Fast Focus Tree`. Vanilla stays unprefixed. Any other last-editor that is not in that file uses its full display name as the prefix.

## Guidelines for using this tool

This software is open source and licensed under the MIT licence.

The assets contained in this repository are licensed under the Creative Commons CC0 1.0 Universal licence (Included in ./ASSETS_LICENCE.md). If you add a new asset you are agreeing it will be available under this licence and that you have the legal right to do so.

Copy-paste Steam BBCode is written as `workshop.txt` inside each generated local mod. Examples of the format live in [`workshop.txt`](workshop.txt), [`workshop/ncr_example.txt`](workshop/ncr_example.txt), and [`workshop/germany.txt`](workshop/germany.txt). Those files start with an AI-usage warning.

The creator of the tool humbly requests that you add the following to the description on Steam Workshop and Paradox Mods should you choose to upload your mod:

```
[h1]AI usage warning[/h1]
[b]This mod was built with AI assistance[/b] (generated by the HOI4 Single Country Focus Tree Generator). If you do not want AI-authored mods, or you do not want to maintain submods against an AI-assisted codebase, this is not the mod for you.

This mod was created using the HOI4 Single Country Focus Tree Generator by [url=https://steamcommunity.com/id/superdmeggs/]DMEggs[/url] available at [url=https://github.com/thethomaseffect/hoi4-fast-single-country-focus-tree-generator]GitHub[/url].
```

Since an unaltered mod will contain assets from other mods used for the thumbnail please be respectful if a change is requested from the asset owner, or feel free to replace with your own. There is no requirement to add this arbitration to use this mod, it is simply considered courtesy and makes it easy for potential contributors to find the codebase.  

## Collections of mods uploaded based on this tool

[TODO](https://steamcommunity.com)
