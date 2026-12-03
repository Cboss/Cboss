# LBmaster configs (live mirror)

Copied byte-for-byte from the server's `profiles\LBmaster\Config\` on 2026-12-03 (Boss: "Do all"). Backups on the server: `.bak-20261203-lbchests`. No licence keys or webhooks in these files.

| File | sha256 (live) | What |
|---|---|---|
| Config/LootChests/config.json | CD4995980AC379F5… | 13 chestConfigs, maxSpawns total 208 |
| Config/LootChests/positionPools.json | 2CA8109DC744EC99… | 20 pools named after houses.json positionPool values (filled by house spawns) |
| Config/LootChests/crashsites.json | 27F846A6D597AC05… | Wreck_Mi8_Crashed + UH1Y, enabled |
| Config/Common/ItemPresets.json | 8C844B4E0EA1E1FA… | +15 LC_* / Helicrash_* loot presets (no cash, no loose ammo, nothing above .308/7.62x54, no .338/Ruger Precision) |
| Config/Common/Currencies.json | 48D504B442DCA0CD… | currencyValues [] (MoneyRuble* don't exist; no cash on this server) |

houses.json is the stock Chernarus file (171/486 building types exist on Sahrani); Sahrani-only buildings need spots placed with the LB admin menu.
