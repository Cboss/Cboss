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
