# Ankimon 2.9

## ⬇ [Download Ankimon 2.9](https://github.com/MaKans1/Ankimon-Fork-/releases/latest/download/Ankimon.ankiaddon)

**New to Ankimon?** Click the link above, then double-click the downloaded file. Anki installs everything, then restart Anki.
**Already have Ankimon?** Same file. Your Pokémon, items and progress are kept.

## 🔄 [Update](https://github.com/MaKans1/Ankimon-Fork-/releases/latest/download/Ankimon.ankiaddon)

**Already playing Ankimon 2.0, 2.5 or 2.6?**
1. Click **Update** above.
2. Double-click the downloaded file.
3. Restart Anki.

It's the same file for everyone, whether you installed everything or only some packages. Ankimon keeps the packages you had, and your Pokémon and progress. In Anki, **Ankimon > Help > Update > Download** gets the same file, in 2.0 too (it downloads the newest version). On the first start after updating, the new badges, item art and battle files are put in place by themselves. Updates come out at most once a day. *Last updated: Nov 30, 2026.*

**If Anki says "Access is denied" while updating** (on Windows, Ankimon 2.0 and the first 2.5 download keep their save file open, and Windows won't let Anki move it): close Anki, start it again while holding **Shift** (add-ons stay off for that session), then Tools > Add-ons > Install from file… and choose the downloaded file. Restart Anki. From this version on, Ankimon closes the file itself, so updating the normal way works.

A fan-made overhaul of [Ankimon](https://ankiweb.net/shared/info/1908235722), the Anki add-on that turns your reviews into a Pokémon adventure. Ankimon 2.9 adds gym ladders in all nine regions (with Alola's totem trials, Galar's Dynamax and Paldea's open world and Terastallization), Mega Evolution, switching in gym battles, travel between regions, smarter wild battles, legendary expeditions, and a progression curve built to last months at your own daily card goal.

It's split into a **core** (general patches: fixes and quality-of-life changes) and three optional **packages** for the big systems, so you can install only what you want. Each one has a README and a CHANGELOG:
[core](core/CHANGELOG.md) · [gyms](packages/gyms/CHANGELOG.md) · [wild](packages/wild/CHANGELOG.md) · [showdown](packages/showdown/CHANGELOG.md)

| Part | What it adds | Needs |
|---|---|---|
| **core** | Ankimon 2.03 plus the 2.x fixes and quality-of-life changes (always installed) | – |
| **gyms** | Gym ladders in every region, badges, level caps, legendary expeditions | – (better with showdown, wild) |
| **wild** | Smarter wild battles, wild levels that follow your badges, team rotation, travel, a registered Pokédex | – (better with gyms) |
| **showdown** | Gym and expedition battles use Pokémon Showdown's simulator, so every move, ability and item follows the real games' rules | gyms |

## Install

1. Download **[Ankimon.ankiaddon](https://github.com/MaKans1/Ankimon-Fork-/releases/latest/download/Ankimon.ankiaddon)** (or from the [Releases](../../releases) page).
2. Double-click it, or in Anki use Tools > Add-ons > Install from file. If you already have Ankimon, Anki asks to replace it. Your Pokémon, items and progress are kept.
3. Restart Anki.

The first time a gym battle starts, Ankimon offers a one-time download (about 40 MB) so gyms follow the real games' battle rules. Choose "Not now" and gyms use the built-in engine.

### Only want some of it?
1. Install the full file as above.
2. In Anki, open **Ankimon > Other > Packages…** and untick what you don't want.
3. Save and restart Anki.

Switch packages back on the same way. Updates keep your choice. showdown needs gyms.

(The core-only file and the package zips are still on the [Releases](../../releases) page for manual installs; to update, use the full file.)

### Updates
Anki won't offer to "update" back to the official 2.03 on AnkiWeb, because 2.9 counts as newer. If Ankimon's authors later publish a newer version on AnkiWeb, Anki will offer it, and accepting would replace 2.9 (your save is kept).

## First start
New players get a short setup:
1. Choose your region (G / Shift+G to browse) and its starter.
2. Enter your daily card goal.

Then the game begins, with no extra restart. Existing players keep their save, region and Pokémon.

## Set your daily goal first

New players set it during the first-start setup; existing players: Settings > Study > **Goal of Daily Average Cards**. The gym intervals and EXP follow your goal: a new gym about every half day's worth of cards (about two a day), whether that's 100 cards a day or 1,000, with EXP scaled so your team keeps pace. Change the goal and the recommended values are filled in for you; each setting shows "For your goal of N cards a day, recommended: X". You can still adjust them.

## What's in each part

### Core
- Real Pokémon names everywhere (Iron Hands, Mr. Mime, Farfetch'd, Nidoran♀), and "Pokémon" spelled the same way throughout.
- Item and Pokédex descriptions use the newest games' text, so no more "POKéMON".
- Move descriptions match Ankimon's one-on-one battles. Howl "Raises the user's Attack by 1"; moves that need a partner say they fail. Only the text changes, not the mechanics.
- Item bag rework:
  - Item info on hover.
  - Heals, cures, revives and X items work.
  - Evolution items list only the Pokémon they apply to; ones too low-level for it are greyed out. Every evolution item in the series can be found (rematch loot, drops and the Mart in its region).
  - TMs have a proper teach screen.
  - Optional level gate for evolution items.
- Pokémon PC:
  - Search by name, nickname or type word ("fire").
  - Stable sorting.
  - A **Can evolve** filter.
  - Enter in the search box only searches.
- Catch upgrades: catching a better copy of a species you own replaces yours instead of piling up duplicates (**Keep Duplicates** sets how many copies you keep).
- **Training points:** your buddy earns 2 a day at your card goal; spend them with the + beside a stat to raise it.
- **Unown letters:** every Unown is one of 28 forms, each its own Pokédex entry.
- **Mega Evolution:** once a day, Mega Evolve one Pokémon for the whole day (the Mega Bracelet and its stone, from Kalos and Hoenn).
- Settings:
  - Short, plain descriptions.
  - Pacing recommendations by daily goal.
  - Settings that no longer did anything are retired.
- The Mart always stocks basic healing items, and there's no daily cash cap.

### gyms
- **Kanto:** the exact Red/Blue ladder (8 gyms, the Elite Four, the Champion) with the leaders' real teams and levels.
- **Johto, Hoenn, Sinnoh, Unova and Kalos:** full ladders like Kanto (8 gyms, the Elite Four and the Champion), with the real teams from Crystal, Ruby/Sapphire, Diamond/Pearl, Black/White and X/Y.
- **Alola:** the full Ultra Sun/Ultra Moon ladder with totem trials (aura, calls for help, a catch and a Z-Crystal), the kahunas, the Elite Four and Hau.
- **Galar:** the Sword/Shield ladder: 8 gyms (you choose Sword or Shield), the Champion Cup and Leon. Leaders' aces Dynamax, and so can yours once you have the Dynamax Band.
- **Paldea:** open world: the 8 gyms in any order ("Where to next?"), levels following the order you take them, then the Elite Four, Geeta and Nemona. Optional Titans; leaders' aces Terastallize, and yours can with a Tera Shard.
- **Switching:** in a battle, ⇄ Switch… shows your bench (HP, types, and which moves hit the foe out now). Switching uses your turn. The Elite Four, Champions and rematched leaders switch too: at most 3 times a battle, and only when it clearly helps.
- **Choose team for me** in the team picker: three Pokémon from your whole PC, with their best moves for this fight (optionally from your TMs, which are never used up).
- **Gym Rematches** with each leader's themed loot (TMs of their type, evolution items and more). After each gym interval you choose a rematch or an expedition.
- **Movesets:** a balanced "Modernized" set by default, or each leader's moves from the original games (setting).
- **Badges and level locks:** each region has its own badges and its own review count toward its next gym; travelling pauses it. Against a leader, the Elite Four, a Champion, a legendary or an expedition, your Pokémon fight at no higher than the opponent's strongest Pokémon. They keep their real level, lower-level Pokémon fight at their own, and moves they couldn't know at that level are sealed. Locks only start once you hold 3 badges in another region, so your first region has none.
- **Expeditions:** pick three, then three floors of trainers' Pokémon and a legendary; beat it to catch it. Damage carries between floors, and you can use items between them.
  - Kanto: Zapdos, Articuno and Moltres.
  - 45 more across the other regions, from Suicune and Lugia to Zacian, Eternatus and Koraidon, each opening on the original games' conditions. Some are a choice of two; Paldea's shrines need their stakes; Galar's towers evolve Kubfu.
- **Badge case** with art for every badge.
- **Without wild:** gyms are Kanto-only and expeditions can't be opened, because travel and the Expeditions menu live in the wild package.

### wild
- **Smarter moves:** both sides choose moves sensibly (buffs, status, the right attack). Your Pokémon uses only the moves you tick in the Buddy menu.
- **Levels:** wild levels follow your badges on a bell curve that widens as you earn them. The top 3% are Alphas, and the higher a Pokémon rolls the more likely it's evolved. Until a region's Champion falls, your Pokémon fight wild ones at no higher than the middle of the region's levels (once you hold 3 badges in another region).
- **Scaled Moves:** a Pokémon above the cap gets a second moveset for that region, with moves it could know at that level (Remember a Scaled Move…). It's filled in for you the first time.
- **Team rotation:** when your buddy faints, your team steps in against the same wild Pokémon. EXP is split: 50% to the final blow, the rest shared. Changing your team mid-fight makes the wild Pokémon flee.
- **Travel** (Game > Travel): one region at a time. Only its Pokémon appear, and each region keeps its own gym progress.
- **Registered Pokédex** with a region filter, plus a badge for completing each region's Pokédex.
- **Rare encounters:** starters (about 1 in 290), roaming legendaries, mythicals and Mewtwo once you've earned them, Kubfu in Galar, and the Paradox Pokémon of Area Zero. Legendaries are always 3-vs-1 battles, and can be shiny.
- **Mew:** meet your daily card goal 7 days in a row, with Kanto's first three gyms beaten, and Mew joins you. Another streak, another Mew.
- **Evolutions:** trade evolutions happen at Lv 37 with high friendship. Evolutions that need a known move happen at a set level instead (that rule is in the core).
- **Popups:** every wild-battle popup can be switched on or off; all are off by default.

### showdown
Gym and expedition fights run on [Pokémon Showdown](https://github.com/smogon/pokemon-showdown)'s simulator (via [@pkmn/sim](https://github.com/pkmn/ps)). Abilities, items, weather, screens, sleep turns and two-turn moves all behave as in the main games. If the helper is missing or fails, the fight falls back to the built-in engine automatically.

## Repository layout

```
core/
    README.md, CHANGELOG.md    the general patches
    files/                     the add-on core (always installed)
packages/<name>/               gyms, wild, showdown
    README.md, CHANGELOG.md    what it adds, what changed
    package.json               what it needs
    files/                     laid out like the add-on folder; build.py copies it in
build.py                       maintainers: python build.py -> dist/release (the files for a GitHub release)
```

## Credits and license

- **Ankimon** by Unlucky-Life and h0tp, licensed GPL-3.0. Ankimon 2.9 is a modified version under the same license (see `LICENSE`).
- **Pokémon Showdown** (MIT) by the Smogon team, and **@pkmn/sim** (MIT) by pkmn. Both are downloaded by the setup script, not included here.
- **Gym rosters** come from the original games, via the pret disassemblies (pokered, pokecrystal, pokeruby) and published references for later generations.
- **Sprite artists:**
  - Mega Evolution sprites (front, back and shiny, Black and White style) by the artists of the Smogon Sprite Project, from [Pokémon Showdown's sprite library](https://play.pokemonshowdown.com/sprites/).
  - Animated Mega Evolution sprites by [Aronousqui20](https://www.deviantart.com/aronousqui20), used with permission. The shiny versions of the eight newest Megas are recoloured from them.
  - Mega Stones by [SelenaEde](https://www.deviantart.com/selenaede/art/Mega-Stone-Base-Set-670820090) (the Legends: Z-A stones and the Dragon Key are recoloured from her set).
  - Legends: Z-A Mega Stone colours and the Pokémon Item Dex by [MBCMechachu](https://www.deviantart.com/mbcmechachu).
  - Item Dex sprites by KryptonLion, 3DJackArt, leparagon, tarei-laokia, sphexidecimal, Tinkatooni and Grand-Emperor-Z.
  - Red and Blue Orbs, Z-Crystals, Tera Shards, the Tera Orb and evolution items by [JorMxDos](https://www.deviantart.com/jormxdos).
- Pokémon and all related names are trademarks of Nintendo, Creatures Inc. and GAME FREAK inc. This is an unofficial fan project, not affiliated with or endorsed by them or by the Ankimon authors.
