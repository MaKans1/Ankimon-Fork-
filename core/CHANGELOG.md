# Core: general patches (changelog)

Bug fixes and quality-of-life changes on top of Ankimon 2.03. The core is always installed; the big systems (gyms, wild, showdown) are separate packages.
## 2.9 (November 2026)
- **Pokédex fits:** the bottom row of names is no longer cut off; if the window is too short, the grid scrolls.
- **Legendary EXP:** beating a wild legendary now gives the EXP a wild battle would (a Lv 63 Groudon: about 2,700, shared by the Pokémon still standing) instead of level × 4 (84 each for three), and the Pokémon level up and evolve from it straight away.
- **View Main Pokémon Front works without GIFs:** the setting now shows your Pokémon from the front or the back with still images too (before, stills were always from the back). If your Pokémon now faces you and you'd rather see its back, set it to Disabled.
- **More animated Megas:** with Reviewer Image as GIF on, Mega Venusaur, Charizard, Blastoise, Mewtwo, Sceptile, Blaziken, Swampert, Aggron, Altaria, Metagross, Latias, Latios, Rayquaza, Diancie and Primal Kyogre and Groudon now animate, and most other Megas now animate from behind and when shiny too.
- **PP for Expeditions:** the Mart now always stocks Ethers and Elixirs, so you can bring PP for the floors where defenders stall with Rest or Recover, and Max Ethers and Max Elixirs turn up as item finds. (They were never found or sold before.)
- **Fossils in their own regions:** fossils now turn up as item finds of their own in the region they come from (Helix, Dome and Old Amber in Kanto, Root and Claw in Hoenn, Skull and Armor in Sinnoh, Cover and Plume in Unova, Jaw and Sail in Kalos, and Galar's four fossil halves, which revive in pairs), and the Mart stocks them only there, so every fossil Pokémon can be found.
- **TMs priced by strength:** Mart TMs cost 1,000, 4,000 or 10,000 by tier, and the Mart stocks mostly the cheaper ones. TMs found while reviewing are low or mid tier; the strongest come from gym leaders' loot and the Mart.
- **Shiny newest Megas:** Mega Scolipede, Scrafty, Eelektross, Pyroar, Malamar, Barbaracle, Dragalge and Falinks now have shiny sprites, animated too, recoloured from their regular ones with each Pokémon's own shiny colours.
- **Mega Metagross from behind:** your Mega Metagross now shows its real back in battle, shiny too (it showed a second front view).
- **Megas look like Megas everywhere:** today's Mega now shows as its Mega (shiny if it is one) in the team window, the buddy button, the team cards on the deck screen and its details, not just in battle.

## 2.8.1 (November 2026)
- **Sharper Mega sprites:** 67 Mega and Primal Pokémon now have hand-drawn sprites in the same pixel style as every other Pokémon (front, back and shiny), from the Smogon Sprite Project, instead of the blurry ones. Your own Mega now shows a real back sprite in battle, and shiny Megas look shiny. Animated Megas are unchanged.
- **Shiny sprites everywhere:** shiny Pokémon (and female and Unown-letter ones) now show their own sprite in the team slots, the evolution screens and the catch-or-release window after a wild battle, not the regular one.

## 2.8 (November 2026)
- **Friendship comes from reviews:** your buddy gains 1 friendship for every 2 cards you review, like training points, instead of 5-9 for every wild Pokémon it beats or catches (a new buddy reached 160 in about half a day). Friendship already earned is kept.
- **Phone reviews find things too:** after a sync brings in cards you did on your phone, Ankimon works out the wild encounters they would have been and rolls each one. A shiny turns up as "While adventuring on mobile, you encountered this shiny ...!" (a non-legendary Pokémon from your region joins you); with the gyms package, legendaries turn up as the usual battle offer.
- **Bag search, Pokemon names:** searching a Pokemon's name ("eevee") also lists, under "Items for Eevee", the items you own that evolve it or evolve into it, and its Mega Stones.
- **Evolution arrows:** a Pokemon with more than one evolution (Eevee, Gloom, Slowpoke...) gets arrows either side of the pink evolution box in its details: click through each evolution's requirement, A-Z.
- **Sylveon:** Eevee now evolves into Sylveon as in Sword/Shield and Scarlet/Violet: 160 friendship while it knows a Fairy-type move (Baby-Doll Eyes Lv 15, Charm Lv 45 or a TM), day or night. It comes before Espeon and Umbreon. Eevee's details explain it.
- **Scaled moves:** moves a Pokemon learns when it evolves (Scizor's Bullet Punch...) now show up in its scaled moveset choices.
- **Bag search:** searching a word like "fire" or "psychic" lists items with it in their name first, then, under "Descriptions that mention ...", items whose description mentions it (Charcoal, Flame Plate, Occa Berry, Fire-type TMs...).
- **Move evolutions:** Pokémon that evolve by levelling up knowing a move (Ambipom, Mamoswine, Dudunsparce, Hydrapple and the rest) now evolve at a set level, no move needed, like trade evolutions: the level the move is learned at, never earlier than Lv 16 for a first evolution or Lv 30 for a second.
- **Item descriptions** for Peat Block, Black Augurite, the Charcadet armors, Metal Alloy, Syrupy Apple and both Teacups.
- **Sacred Ash** revives your whole team. **Light Ball** and **Iron Ball** can be held (they were treated as Poké Balls).
- **Fewer useless items:** Amulet Coin, Cleanse Tag, Escape Rope, Exp. Share, Luck and Pure Incense, Pass Orb, Poké Doll, Poké Toy, Smoke Ball and the Relics are no longer sold or found.
- Peat Block and Black Augurite found in the wild could land in the bag under a name that hovering and evolving didn't recognize.
- **Ankimon Mart:** full item names with an Owned count under each, plain buy buttons that buy one with a click (no pop-up), and text, icons and buttons that shrink so every item fits the window. The window remembers its size.
- **Sell Duplicate Items** in the Mart sells the spares of items that are never used up (evolution items, held items, TMs, Mega Stones...) for half their price and keeps one of each. It lists them first. Potions, berries, balls and fossils are never counted.
- **Shiny wild Pokémon** are more common.
- **Rare wild Pokémon** no longer turn up almost twice as often once your trainer level passes 10 (a leftover rule from the original Ankimon).
- **Recalibrate progression speed** in Settings, under the daily card goal: sets the gym interval, the waits after a loss or "Not now" and the EXP multiplier for your goal, and saves them.

## 2.7 (October 2026)
- **Mega Evolution, once a day:** with the Mega Bracelet, use a Mega Stone from the bag (Evolution Items) on a matching Pokémon. It stays a Mega until Anki's next day change, in every fight and every region. One Mega a day; stones are never used up.
  - **Wild battles:** a Mega fights with its Mega stats, types and ability, a few levels above the region's level cap (never above its own level), and shows its Mega sprite.
  - **Getting them:** the Mega Bracelet comes from Korrina (Kalos) or Norman (Hoenn), with your pick of that region's three starters and the Mega Stone for its final form. More stones turn up as rare finds in Kalos and Hoenn; legendary stones and the Red and Blue Orbs come from Champions (gyms package).
  - **Mega Rayquaza:** collect every other Mega Stone.
  - 74 Mega Stones and Orbs. Animated Mega sprites by Aronousqui20; Mega Stone icons by SelenaEde (the Legends: Z-A stones recoloured from her set, in MBCMechachu's colours); the Red and Blue Orbs and other item icons by JorMxDos.
- **Welcome to Ankimon 2.x:** starting region, daily card goal and catch behaviour in one window. Players coming from the original Ankimon see it once on their first start; new players see it after choosing a starter.
- **Reviewer buttons:** Show Pokémon Buttons applies right away, and the Catch/Defeat buttons hide while Automatic Battle is 1, 2 or 3.
- **Diggersby's** back sprite shows at its proper size (the sprite pack's copy was twice as big).

## 2.6 (October 2026)
- **Unown letters:** each Unown is one of its 28 forms (A to Z, ! and ?), shown in its name and sprite everywhere. Every letter is its own Pokédex entry, and a catch upgrade only replaces an Unown of the same letter.
- **Training points:** your buddy earns a point for every half of your daily card goal you review (2 a day at your goal). Only the buddy you chose earns them, not a teammate who steps in after it faints. Spend them with the **+** beside a stat in the Pokémon's details to raise it; a maxed stat shows MAX, and a Pokémon with all six maxed shows PERFECT. Points you already had are kept. Friendship no longer gives points (friendship evolutions are unchanged).
- **Evolution items:**
  - items the newer games added for older Pokémon now work: Thunder Stone on Magneton and Charjabug, Leaf Stone and Ice Stone on Eevee, Prism Scale on Feebas, Ice Stone on Crabrawler;
  - Oval Stone, Razor Claw and Razor Fang are used from the bag like stones;
  - new items with their own art: Metal Alloy, Syrupy Apple, both Teacups, Chipped Pot and the seven Sweets;
  - every evolution item can be found: random drops and the Mart only offer the ones for Pokémon of the region you're in, and each is in a gym leader's rematch loot there (gyms package).
- **Pokémon details:** hover the ability for what it does; how the Pokémon evolves is always shown.
- **Team picker:** Sort by name, Pokédex number, average IV or level.
- **Keep Duplicates** (Settings): how many copies of each species catch upgrades keep.
- **Type chart:** seven matchups now follow the current games (Ghost is super effective on Psychic, Fighting resists Dark, Ice is resisted by Fire, and Poison/Bug and Dark/Poison/Steel are fixed). It drives the effectiveness tags on gym move buttons.
- **Help > Install Showdown:** the battle-engine download on demand.
- Pacing: a gym about every half day's cards at your goal; see Settings for the recommended values.
- Fixes: Remember Attacks updates the move list right away; the Friendship label is no longer cut off; saving your team shows one popup instead of two; the Mart no longer lists reward-only items.


## Names and text
- **Real Pokémon names.** Wild Pokémon used to be named by an internal lookup key, giving "Ironhands", "Jangmoo", "Farfetchd" and "Mr. mime". They're now "Iron Hands", "Jangmo-o", "Farfetch'd" and "Mr. Mime". Saved Pokémon are migrated once.
- **Correct forms.** 15 species used to resolve to an alternate form: every wild Rockruff was Dusk Form, Arceus and Silvally were always Water type, and so on. They're now the base form.
- **"Pokémon"** is spelled the same way in every menu, message and description.
- **Item and Pokédex descriptions** use the newest games' wording. The oldest games' all-caps text ("POKéMON", "POKé BALL") and mid-word line breaks are gone.
- **Move descriptions** match Ankimon's one-on-one battles (112 moves). Examples:
  - Howl now says "Raises the user's Attack by 1."
  - Earthquake says "Double damage on Dig." instead of "Hits adjacent Pokémon…".
  - Moves that need a partner (Helping Hand, Coaching…) say "Fails in a one-on-one battle."
  - Only the text changed; how moves work is untouched.

## Item bag
- Hover an item's sprite or name for its description. The "More Info" button is gone.
- **Items that act directly:** heals and healing berries heal your buddy; cures and status berries cure it; revives bring back a team member who fainted this battle; X items, Dire Hit and Guard Spec boost your buddy for the current battle.
- **Other items:** flavor berries can be fed (+friendship, and EV berries lower that EV); battle berries and held items can be given to hold.
- **No more "Not implemented yet":** items with no use outside battle show a greyed button saying where they work (PP items between expedition floors; Poké Balls aren't needed).
- **Evolution items** list only the Pokémon they evolve. The button is greyed if none qualify, and Pokémon below the level gate are listed but greyed ("Needs Lv 16").
- **Evolution Items Need A Level** (setting, on by default): Lv 16 for a first evolution, Lv 30 for a second.
- **TMs** use the same tiles, with a Teach… screen listing the Pokémon that can learn the move.
- New bag filters: Berries and Battle Items. Long button labels no longer get cut off.

## Mart and cash
- An **Always In Stock** section of basic heals and revives (no Poké Balls).
- No daily cash cap.
- The shop no longer resets the game's random numbers when it restocks.

## Pokémon PC and pickers
- **Search** understands names, nicknames and type words: "fire" lists every Fire type, "fire char" Fire types with "char" in the name. The same search is in the team, XP Share, buddy and item pickers.
- **Can evolve filter:** Pokémon that can evolve right now, by level, by friendship, or with an evolution item in your bag.
- **Sorting** is stable: equal values no longer reshuffle between refreshes, and names sort without regard to case.
- Pressing Enter in the search box only searches; it no longer "clicks" the first Pokémon.

## Catching and EXP
- **Replace Duplicate Catches:** catching a better copy of a species you own replaces yours (same team slot) instead of adding a duplicate. Within the **Duplicate Level Window**, better IVs win; beyond it, the higher level wins.
- Regular and shiny copies are kept separately.
- **EXP multipliers** for defeating and for catching (catches give a share of the defeat EXP).
- Moves learned or forgotten take effect immediately in battle, without restarting Anki.
- Card grades no longer change battle damage.

## Battle screen
- Move buttons and hover cards show type, category, power, accuracy and PP.
- Pop-up messages stack instead of drawing on top of each other.

## New players
- **First start is a short setup:**
  - choose your region (G / Shift+G or the arrow keys to browse) and one of its three starters;
  - then enter your daily card goal, which sets gym pacing and EXP to match.
  - You start in the region you picked, and the game begins right away, with no Anki restart after choosing.
- **What's new:** notes now come from this project, so the confusing "Ankimon Experimental - Version UNKNOWN" popup is gone. Nothing is shown when you're offline.

## Partner-only moves removed
These moves do nothing in Ankimon's one-on-one battles, or only help the opponent, so no Pokémon learns them any more:
- by level-up, in the wild, or by TM;
- **Removed:** Helping Hand, Ally Switch, Aromatic Mist, Coaching, Dragon Cheer, Hold Hands, Follow Me, Rage Powder, Spotlight, After You, Heal Pulse, Floral Healing, Decorate and Instruct.
- **Your Pokémon that knew one** get the strongest move they could have learned by their level, or keep 3 moves until they learn more.
- **Kept:** moves that also help the user (Howl, Gear Up, Magnetic Flux, Life Dew, screens, guards).

## Catching and the Pokédex
- **Upgrade Behavior** (Settings > Battle, under Replace Duplicate Catches):
  - *Prioritize Level*: the higher level always wins.
  - *Prioritize Average IV*: better IVs win within the Duplicate Level Window, and the higher level wins beyond it.
- **Favorited Pokémon are never replaced** by a catch.
- **Pokémon that evolve in different ways keep one copy per evolution:** Eevee keeps your 8 best, Ralts and Kirlia 2 (Gardevoir and Gallade), Tyrogue 3, Oddish and Gloom 2, and so on (23 species). Until they're full, a new catch is simply kept; after that it replaces your weakest copy if it's better.
- **Evolving registers the new species in the Pokédex straight away** and checks region Pokédex badges.
- **The Pokédex shows what you caught today.** It used to keep showing your collection as it was when Anki started, so new catches and evolutions looked uncaught until a restart.
- **Region buttons filter the Pokédex grid** (All, Caught and Not Caught within that region). Before, they only changed the page count and progress line.
- **Automatic Battle defaults to 3** (catch new species and better copies, otherwise defeat for EXP) for new players.

- **Choose Pokémon Team:** each slot shows its held item; right-click a sprite or name for that Pokémon's moves and held item (forget, remember, TMs).

## Readability
- **Text colour follows the background:** every window that paints its own background (starter screen, evolution, battle popups) now sets a matching text colour, so text is readable in light and dark mode on every system. It was black on black in macOS light mode.
- **First-start popups** (daily goal, "ready!") use Anki's own theme.
- **Item names:** item drops and gym loot use the official names ("Super Potion", "PP Up"), and TM drops name their move ("TM Aerial Ace") instead of a sprite file name.

## Popups
- **Show Item Pickup Popups** (Settings > Battle > Wild Battle Popups, on by default). Off: items you find while reviewing still go into your bag, without the "You received an item" window.

## Fixes
- **Monthly gift Pokémon** now arrives even if you don't own last month's. Before, the check for last month's Pokémon crashed and nothing was awarded, every time Anki started.

## Settings
- **Goal of Daily Average Cards** drives pacing. Gym intervals and EXP each show "For your goal of N cards a day, recommended: X", and are filled in when you change the goal. The target is about four months to clear all gyms and expeditions at your goal.
- New defaults for the default goal (100 cards a day, 2 cards per round):
  - 50 cards between gyms (a gym about every half day's cards);
  - 30 before a retry;
  - 20 after "Not now";
  - EXP ×10.
- Short, plain descriptions for every new setting.
- **Retired** (hidden; their values stay in your config):
  - Card Max Time and Styling in Reviewer: nothing read them.
  - Allow Choosing Moves: it popped a dialog every round and halved EXP; the Buddy menu's move ticks replace it.
  - Pop-Up on Defeat: replaced by the Wild Battle Popups toggles.
  - Remove Level Cap: only affected Lv 100.
- "Fight Hotkeys" is now "Hotkeys". The catch/defeat keys apply when Automatic Battle is 0.

## Packages
- **Ankimon > Other > Packages…** switches gyms, wild and showdown on or off (restart to apply). Your Pokémon and progress are kept either way.
- **One update file for everyone:** updating with the full file keeps the packages you had, including for players who installed only some of them.
- **Help > Update** downloads the newest Ankimon 2.x (Ankimon.ankiaddon) and shows the steps. It used to download the original Ankimon, which would have replaced 2.x. In 2.0 the same button gets the newest version.
- **Updating from inside Anki works:** when Anki installs an Ankimon update, Ankimon first closes its save file and log (on Windows the update used to stop with "Access is denied").
- **New items:** Z-Ring and Z-Crystals (Alola), Dynamax Band (Galar), Tera Orb and Tera Shards (Paldea), Herba Mystica (eat it from the bag) and the four ruinous stakes. Key items have no Use button, and none of these are random drops.
- Package files that live in user_files (badge art, the Showdown helper) now update with the add-on. Before, Anki kept the old copies.
- The core runs with any combination of packages:
  - without **gyms**, no gyms are offered;
  - without **wild**, wild battles are the classic random-move ones (`functions/wild_fallback.py`).
