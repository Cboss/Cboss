# AIConvoy routes (live 2026-12-01 ~20:30 CST, Boss-requested)

10 road-following routes generated from the SahraniPlus road network
(@2978904456 sara_world.pbo -> SahraniPlus.wrp road-net parts; nodes merged within 1 m,
dead ends joined within 14 m, cost gravel x1.4 / mud x4). Waypoints every 15 m, Y from road points.
Validated against Boss's recorded route: 3,593 m vs 3,577 m, mean deviation 5.3 m.

Non-waypoint fields copied from Boss's Recorded_2026-12-01_00-33-56: Enabled 1, SpeedKmh 30.0,
VehicleSlots [M1025, Truck01, M1025, BTR43_Woodland], CrewSlots [Mercenaries 10, Driver, Mercenaries 10, Driver].
Old Recorded + Route6/Route7 + KnownConfigFiles.txt backed up in profiles\AIConvoy\_backup-20261201-routes\.
Route JSONs live only (not mirrored, ~340 KB); hashes below. Generator: dayz-server/tools/aiconvoy-routes (gen_routes.ps1 -Work <folder>; reproduces all 10 byte-for-byte; town pairs near the bottom, Router.GapTol 14 m).

| File | Route | Waypoints | Bytes | SHA-256/8 |
|---|---|---|---|---|
| Route01.json | Cayo-Paraiso 6.3 km | 425 | 36527 | F9ABB859 |
| Route02.json | Ortego-Obregan 5.1 km | 341 | 29349 | 2970A8EA |
| Route03.json | Dolores-Gulan 5.0 km | 335 | 28731 | F8E7FA0F |
| Route04.json | Corazol-Everon 4.0 km | 271 | 23401 | ABC0729C |
| Route05.json | Mercalillo-Bagango 3.8 km | 259 | 22692 | 8DB0D214 |
| Route06.json | Bagango-Pita Airfield 5.4 km | 363 | 31583 | E0765F48 |
| Route07.json | Tlaloc-Carmen 6.0 km | 402 | 35256 | 397B1947 |
| Route08.json | Carmen-Mataredo 5.2 km (2026-12-02: resampled to 8 m, 20 km/h after stalls) | 646 | - | F7DE7F06 |
| Route09.json | Mataredo-Hunapu 8.9 km | 596 | 51551 | 4E481C76 |
| Route10.json | Camp Baros-Masbete 9.0 km | 604 | 52413 | 1E1B9A32 |

Antigua has no road link to the mainland.

2026-12-02: AIConvoySettings MaxConvoyLifetimeSeconds 1800 -> 2700 (live 8F73C0B8). Nemsis nm_ presets removed from LootPresets; HM pools Buttstocks/Food/Grenades/Handguards/Modded/Muzzles/Survival -21 nm_ entries (live only).
