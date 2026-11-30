
## Live drift 2026-11-30 (Boss-approved, not yet in masters.json)
Duck event (backups .bak-20261130-duck):
- NEW env/duck_territories.xml EF989156E630D42B4B9D613F12048877667B626B432D6B4D4E88239D1A6D6AD3: 1 territory, 164 Zone_duck (dmax 3, r 100) from cfgeventspawns *Boat*, hippo zones, 24 Isla/Playa/Cabo/Rio/Marisca/Palomas locations, 350 m spacing.
- cfgenvironment.xml 17BBC653 -> 13A4E341557D6766: file line after rhinoceros; Ambient territory AmbientDuck (DZAmbientLifeGroupBeh), BRDK_Duck_nml M1/F2, globalCountMax 60, zone 1-3, near 25 far 100. Inserted before HEN.
- events.xml E4F7F732 -> CBB01BE4B0BD9158: AmbientDuck before AmbientHen, nominal 6 max 60 lifetime 33 restock 15, child BRDK_Duck_nml 2-5.
TODO: add matching masters.json edits + store duck_territories.xml original.
