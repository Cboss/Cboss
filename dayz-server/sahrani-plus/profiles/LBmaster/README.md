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
Mirrored 2026-12-03: profiles/AIConvoy/LootPresets.json 72F5EE12… (+4 key presets) and mpmissions CustomTypes/Donut/cfgRandomPresets.xml 37BD21EA… (keys in donutValuables; registered type=randompresets in cfgeconomycore). AirdropSettings.json F4938D0E (keys 0.02 in Military containers) stays live-only.

## 2026-12-03 locked-chest split + raid explosives (Boss: "Go, and do the keys also", "explosive stuff in high tier")
config.json 177899164BC02A2C… : Police open (max 10) + locked Police Evidence Locker (max 5, Key1_Blue); Medical open (max 12) + locked Medical Supply Cabinet (max 5, Key1_White). All locked chests 4-7 items, lootHealthMin 0.85, better presets.
ItemPresets.json 5ABAE8944E985DFA… : new locked presets; LC_Military_Rare + Helicrash_Rare get raid explosives (BSBB_C4Stick 20%, C4Homemade 20%, C4Heavy 10%, Plastic_Explosive 20%, ImprovisedExplosive 20%, RemoteDetonatorTrigger 30%, ExpansionSatchel 10%, ClaymoreMine 20%, LandMineTrap 20%; ~1 explosive per 4-5 chests).
keynames.json 866E1085CDA872D5…, crashsites.json B76F1667E4D0743D….

## 2026-12-03 Sahrani house spots (Boss: "Okay, you can do it"; backup .bak-20261203-sahranihouses 4A168C42…)
houses.json live 41C25D9E19CA4A12… (1.63 MB; the stock file isn't kept in the repo). 486 -> 626 house types: +140 Sahrani buildings, 383 spots built from mapgroupproto.xml container points (floor level, up to 3 per building, at least 2 m apart, orientation 0,0,0). By pool: Civilian 68/194, Military 27/76, Industrial 15/34, Farm 13/30, Hunting 6/16, Church/Medical/Police/Store 2/6 each, Firefighter/Office/School 1/3 each. 39 groups skipped (ruins, walls, wrecks…).
`houses.sahrani-insert.txt` (C729A8ED…) is the exact text inserted into the stock file at character offset 1,471,690, right after the last house's closing `}`. Stock file + insert = live.
