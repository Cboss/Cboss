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

## 2026-12-03 keys (Boss: "go with that"; backups .bak-20261203-lbkeys)
keynames.json 36DBE760… (Key1_Red "Military Armory Key", Key1_Blue "Police Evidence Key", Key1_White "Medical Supply Key", Key2_Yellow "Heli Crash Key", Key2_White "Rare Heli Crash Key"; single use, deleteOnRuined 1), config.json 4B389B79… (keys on Military Rare/Police/Medical), crashsites.json 7E84AD4B… (heli normal Key2_Yellow, rare Key2_White). Key types: mpmissions CustomTypes/LBmaster/LB_LC_Keys_types.xml C88E6310… (Red 3/1, Blue 4/2, White 4/2, Key2_Yellow 4/2, Key2_White 2/1).
Also live, not yet mirrored here: profiles/AIConvoy/LootPresets.json 72F5EE12 (+4 key presets), AirdropSettings.json F4938D0E (keys 0.02 in Military containers), Donut cfgRandomPresets.xml 37BD21EA (keys in donutValuables).
