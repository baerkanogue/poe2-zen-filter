# Path of Exile 2: Market Evaluator & Filter Generator

## Zen Filter

This filter is based on those problems I had with other filter generators:
- **Too much gear loot.** Focusing on immutable objects with known value permits to spend most of the time playing the game, instead of carrying gear, identifying, reading their stats, evaluating their price etc...
- **Too many colors and tiers.** Having the minimum of tier types allows to easily estimates any ground loot value. 
- **Too little tiers.** Having the higest tier starting at ~1 div value makes super lucky drops feel less special. Now a super expensive item comes into special super high tiers, with unique sounds and theme making their drop super exciting.
- **Opaque automatic tiering.** Be sure that the items are in the correct tier with the latest real market data.

!!!! PUT IMAGE HERE


## Market Evaluator

**Evaluates item prices across [the following categories](#evaluated-categories) against Divine Orbs, using data from *[poe.ninja](https://poe.ninja)*.**

This helps to create items tiers for the **loot filter**.

![screenshot](chart_screenshot.webp)

### How does it work? 

The script retrieves pricing data for the current trade league from *[poe.ninja](https://poe.ninja)*'s *[API](https://poe.ninja/docs/api)*.  
Prices are normalized to eliminiate the effects of market-wide price shifts.

During the league, the overall market price level will inflate. This means that looking at an item's displayed price on *[poe.ninja](https://poe.ninja)* or in the in-game *Currency Exchange* does not always give a good picture of its value compared to other items.

Prices are converted to Divine Orb values and then normalized using an arbitrary score of 1 million for the most expensive item. All other scores are calculated relative to it.

**The resulting score is not a Divine Orb price**. It represents the item's **relative market value** compared to other items in the dataset, independently of broad market-wide price changes.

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

### Running 

```bash
# Linux
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```
```pwsh
# Windows
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
py main.py
```