# Hunter_Mods live state (2026-11-29 ~21:30 CST, Boss-approved)

Backups on server: `*.bak-20261129-stz`. Takes effect next restart.

## HM_Secure_The_Zone/HM_Settings_Secure_The_Zone.json
DEE70304... -> C344C6A245E437515AC9DBAF7206CC3BED63A3538C081A29184A482A7A880797 (16172 B). Webhook = placeholder.
Changed zonesTypes + secureZones only; timers as Boss's upload (2700/2700, maxPerRestart 4).
- T1 3x10 mult 1.15, SP police/citizen/prisoner zmb. T2 6x14 1.15 NBC + SP soldier. T3 11x18 1.2 SP heavies + BRDK army.
- 20 zones on cfgeventspawns ground points, >=150 m from AI missions, >=200 m apart:
  - T1: Ortego, Dolores, Cayo, Paraiso, Somato, Hunapu, Obregan, Modesta police stations
  - T2: South Border Base, Dolores Guard Post, Camp Baros, Cayo Army Barracks, Mercalillo Army Camp, Bagango Army Outpost, Corazol Checkpoint
  - T3: Paraiso Intl Airport (9545,142.7,9887), Cala Marisca (2503,16.0,2834), Rio Pallido/Antigua (18209,10.8,18020), Pita Airfield Barracks, Angeles Fortified Post
- 2026-12-01 (Boss-approved, backup `.bak-20261201-ap`): C344C6A2... -> 582C480983238BB5D37C681F7D17A3D0C0E1165D25DD6C61EFC70E1657A44BEF. Appended Pack 11 AP zombies to zombieList: T1 +AP_zmb_omon (11); T2 +AP_zmb_kamikaze, AP_zmb_kamikaze_nobomb (9); T3 +all three (14).
- 2026-12-01 late (Boss-approved, backup `.bak-20261201-donutspawn`): 582C4809... -> 90AF5D9CCCE37F397D69E840BD171FD5F2A8FCAED298E1B67BE25EEB0BD22CA9. Donut zombies: T1 +4 police (15); T2 +usSoldierIII/IV, NBC (12); T3 +soldier_normalIII-VI, Armyofficer_No_Arms (19).

## LootPools/Pools (33 files, +1118 entries appended; originals untouched)
Count before->after, old sha8 -> new sha16:
Ammo 47->49 A0701EB8->72B610C6C0BB7A7A; AssaultRifles 65->100 60075F87->32B518CB0C49D736;
BackpacksMilitary 22->74 66FCA509->0E0367D295F6B2B5; Belts 8->24 2834016F->0D5970AA50FF7E47;
BoltRifles 17->33 138FD91D->448047311EDFA2BB; Buttstocks 16->68 53CBBF1C->3F21C3D4B5F944BF;
Drinks 11->16 D5412BBB->4B37972A799B949B; Electronics 13->17 9F302667->2958F9E015FD8BBC;
Explosives 8->9 708A34B5->2BDFC71A68D53E9B; Eyewear 17->18 C1E3439A->FBA597A8A47626D2;
Food 43->182 070F7BAB->2DDD450E964CE4F0; GearAttachments 9->132 E8F16F45->DDC01D34509F16EA;
GlovesMilitary 11->13 0CF400A2->4C6235E5E4C7192F; Grenades 11->15 F2DAB35F->0601021C079ABBAF;
Handguards 10->28 7908E534->C7F6122722026550; HatsMilitary 21->37 7EEDA808->A6F5CA5567F570D6;
HelmetsMilitary 76->221 8FCC418C->C2FED84A847F365E; HuntingRifles 7->12 30798124->A78C1D21EA9058C8;
Magazines 85->179 0A67323B->D12D3899E10DE3B0; MarksmanRifles 5->16 440FC1D2->B5E64BCBCCB0D7FA;
MasksMilitary 12->69 DAB7163D->14669DE667D192BD; Medical 18->71 1074DD93->3CDEEB574734492A;
Muzzles 7->35 3AF72657->17F819E046CFA54F; Optics 43->101 F4742A18->376A6724A2F05B41;
PantsMilitary 16->29 ED7703D9->E1897D39622E4497; Pistols 23->27 97549FEE->40BCACCC320B2940;
ShoesMilitary 15->18 3AE87B70->5A0974F95E7AD0F2; Shotguns 10->15 5A348BEB->19F06A797C8F3EAD;
SMGs 8->19 D19E7ECB->99E27D521D65BBA6; SpecialWeapons 4->13 BCEB921A->B6A55404F775A52D;
TopsMilitary 24->39 683D9F0D->E1CCF04BB1CA5112; VestsMilitary 22->135 127F1929->0C89D5118067E54C;
WeaponAccessories 10->18 28ABB7B3->B9FA945D2622940A

Rules: no .50/12.7, no *338 except Expansion_AWM 0.03 in MarksmanRifles; no loose Ammo_*, flares, Khaos, Mass, YRTSK, Munghards.
Known pre-existing: many original entries name classes not on this server (e.g. HelmetsMilitary 56/76, AssaultRifles 32/65, loose Ammo_* in Ammo). Cleanup = later task.
Full bundle (34 files) kept on server only: stz_bundle.zip sha256 F1F53D81997B7046A54AE53F19C00CDE4A62548C363642602D462E12CF043208.

## Pool cleanup (Boss 2026-11-29 21:00 CST) — supersedes pool hashes above
Backups `*.bak-20261129-poolclean`. Removed 516 entries (classes not in registered types or ignored, all loose Ammo_*, dead attachment names). Kept 95 vanilla classes missing from types but present in the game (ClassDump scope 2, DZ_* patch, \dz\ model, not "Type does not exist" in RPT).
Count before->after, new sha16:
Ammo 49->22 40157A35A6AB302D; AssaultRifles 100->72 C49720A09D242F3C; BackpacksMilitary 74->72 ABD0882456422374;
BaseBuilding 18->13 16FA2AA4F65A379F; Belts 24->22 1BAE4BAEEDE44DDF; BoltRifles 33->26 741F9EADBDDC3EEE;
Buttstocks 68->65 8BBFDD3E3E987778; Drinks 16->14 C8FACE1A7CE8D265; Electronics 17 (unchanged);
Food 182->181 EF354CD18FBF6DC7; GearAttachments 132 (unchanged); GlovesCivilian 20->19 F52828580C4FC935;
GlovesMilitary 13->12 4FD7243787757F5E; Grenades 15->14 171D563096A997AF; Handguards 28->27 449C0944C4ADE3D9;
HatsCivilian 75->72 B298B25CC65AE857; HatsMilitary 37->36 4E18EFB01EF73B38; HelmetsMilitary 221->165 7733C854869949D7;
HuntingRifles 12->8 EACDD1047BE1551B; Knives 7->6 625343106B957158; Magazines 179->140 2AD4E0A3AAF2E816;
MasksCivilian 28->27 C6418953D85BE105; MasksMilitary 69->64 E5AECF8EEAD7F304; Modded 440->202 A6349FC989EADFC9;
Muzzles 35->33 4A516E64774EC093; Optics 101->83 D227780D9232762A; PantsCivilian 101->99 36A8DC0E3FADCC2B;
PantsMilitary 29 (unchanged); Pistols 27->21 FE3245254508428E; Shotguns 15->9 51A15AB4A740CCF3;
SMGs 19->16 D0DD3031D9B23CFA; Survival 153->116 E0A3E9324A853510; Tools 29->25 826F9D925D7EB443;
TopsCivilian 152->148 F52907C4A757C1ED; TopsMilitary 39 (unchanged); VestsCivilian 12->11 1BEE9EDD7F7CDE89;
VestsMilitary 135->134 36AC6A070B870759; WeaponAccessories 18->15 E78BAB36A2DD3C42

Open (report only, not edited): Ambulance zombies are Chernarus names (use ZmbM_SP_ParamedicNormal_*); Bunker zombies ZmbM_PatrolNormal_* not on server; Mystery_Boxes has 17 loose Ammo_* + Mp133Shotgun.

## HM fixes 2026-11-30 (Boss-approved; backups .bak-20261130-hmfix; files hold webhooks, not stored in repo)
- HM_Settings_Ambulance.json E36B939F115DE5B9 -> 423E5413F9C2358C: zombies 6 -> 15 (kept originals, + ZmbM/ZmbF_SP_ParamedicNormal_*, ZmbM_DoctorFat, ZmbF_DoctorSkinny).
- HM_Settings_Bunker_Event.json F19D603621B2B8F3 -> 6DE28B38A3AF9BA0: all 4 lists + SP north_soldier(+Heavy), ussoldier_desert/woodland(+Heavy), ZmbM_usSoldier_normal_Woodland.
- HM_Settings_Mystery_Boxes.json E7C11F46F87A6BA6 -> C376A234704DF2FF: 17 loose Ammo_* -> matching AmmoBox_*; Mp133Shotgun -> Izh43Shotgun (FNP45_MRDSOptic dropped).
- HM logs nothing for non-existent Chernarus zombie names (silent no-spawn).

## 2026-11-30 CookZ removed (Boss dropped CookZ)
Food.json 181->112 (69 CookZ_* removed) EF354CD1->1051437BD8AC1ED6667B7E85EF233F4DAF42DD521B5C20F7050A296514B4884A. No other pool or HM file had CookZ.

## 2026-11-30 creatures removed (Boss: not realistic)
Survival.json 116->90 (26 BRDK creature-pack parts removed) E0A3E932->136B16D251FC30E323A944A2EB1CA8A6B146F3E33D7DC5F67B15C6AF8A96738D.

## 2026-12-02 Ambulance spot moved (Boss; backup .bak-20261202-amb; file holds webhook, not stored in repo)
HM_Settings_Ambulance.json 423E5413F9C2358C -> A518A03C7DDA3C75091F2C11AA9F47FBE686789D93479843F2F8A52ADA7AA9D7: one spot moved 6222/51.41/17336 -> 5941.4/26.31/16725.0 (on asphalt), ori -> 174.5 0 0; chance 0.33 and 20 zones unchanged.
