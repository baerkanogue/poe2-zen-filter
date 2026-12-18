# Path of Exile 2: Market Evaluator & Filter Generator

- [Why this filter exists?](#zen-filter)
- [How are tiers created?](#how-are-prices-evaluated-into-tiers)
- [What are the tiers color?](#tiers-colors)
- [How to run the project?](#running-the-project)

## Zen Filter

This filter is designed around the problems I encountered with other loot filters:

- **Too much gear loot.** Focusing on standardized items with predictable market values means spending less time picking up, identifying and evaluating gear, and more time actually playing the game.
- **Too much horizontal complexity.** Other loot filters use numerous colors and visual distinctions for things like rarity, sockets, quality, stack size etc... It becomes difficult to remember what each color represents. This filter simplifies that by assigning almost all items to tiers based on market value. This makes evaluating ground loot effortless.
- **Too few tier verticality.** When the highest tier starts at around 1 Divine Orb, extremely valuable drops don't feel special enough. The highest-value items now have their own exclusive tiers, with unique sounds and visual effects to make those exceptionally lucky drops super exciting.
- **Opaque automatic tiering.** Other filter generators don't always make it clear how items are assigned to tiers. This filter uses normalized market values for tier assignment, which makes the tiering useful and transparent.

!!!! PUT IMAGE HERE


## Market Evaluator

**Evaluates item prices across [the following categories](#evaluated-categories) using data from *[poe.ninja](https://poe.ninja)*.**

![screenshot](media/chart_screenshot.webp)

### How are prices evaluated into tiers? 

The script retrieves pricing data for the current trade league from *[poe.ninja's](https://poe.ninja)* *[API](https://poe.ninja/docs/api)*.

When evaluating an item value for a loot filter, **looking at it's market value is not enough**, because of **natural market-wide price inflation** during the league lifespan.
Inflation will make most items shift up in tiers during the league, which is unwanted.

Prices here are normalized using an arbitrary reference value of 1 million for the highest value item.  
All other scores are calculated relative to it to eliminiate the effects of market-wide price shifts.

**The resulting score represents the item's real purchasing power.**

### Tiers colors

Tier | Colour
-|-
GOD | <span style="display:inline-block;width:200px;height:20px;background-color:#ffffff;border-radius:10px;"></span>
S | <span style="display:inline-block;width:200px;height:20px;background-color:#fba6feff;border-radius:10px;"></span>
A | <span style="display:inline-block;width:200px;height:20px;background-color:#FFD14AFF;border-radius:10px;"></span>
B | <span style="display:inline-block;width:200px;height:20px;background-color:#FF4935FF;border-radius:10px;"></span>
C | <span style="display:inline-block;width:200px;height:20px;background-color:#78DF76FF;border-radius:10px;"></span>
D | <span style="display:inline-block;width:200px;height:20px;background-color:#6892FDFF;border-radius:10px;"></span>
UNIQUES | <span style="display:inline-block;width:200px;height:20px;background-color:#FF8237FF;border-radius:10px;"></span>
GEAR | <span style="display:inline-block;width:200px;height:20px;background-color:#97FFE9FF;border-radius:10px;"></span>
WAYSTONE | <span style="display:inline-block;width:200px;height:20px;background-color:#C98EFF;border-radius:10px;"></span>

### Evaluated categories

- Currency
- Fragments
- Abyss
- Uncut Gems
- Lineage Support Gems
- Essences
- Soul Cores
- Idols
- Runes
- Ritual
- Expedition
- Delirium
- Breach
- Verisium
- Forgemarks

### Running the project

**You need [Python](https://wiki.python.org/python/getting-started/BeginnersGuide/Download.html) installed to run this project.**  
**[Download](https://github.com/baerkanogue/poe2-zen-filter/archive/refs/heads/main.zip)** the project as ZIP file, extract it and run **[run.sh](run.sh) for Linux** or **[run.ps1](run.ps1) for Windows**.