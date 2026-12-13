Tokyo Mono Hara Shi: Karasu no Mori Gakuen Kitan - English translation patch v{version}
========================================================================================

Unofficial English fan translation of Tokyo Mono Hara Shi: Karasu no Mori Gakuen Kitan
(PSP, Atlus, 2010). This zip holds only the patch; you need your own dump of the Japanese game.


Base image (must match exactly)
-------------------------------
Tokyo Mono Hara Shi - Karasu no Mori Gakuen Kitan (Japan).iso   (Redump)
Size   968,622,080 bytes
CRC32  45E4EECA
MD5    f4b2213627197cb5f9c97c2d202f0257
SHA-1  1d68889899448f0374eddb4b199b9aa827ae9f7b

A CSO/CHD, another revision or an already-patched copy will not work: convert back to a plain ISO first.


Applying the patch
------------------
The patch is an xdelta3 file: {patch}

  Windows: Delta Patcher or xdelta UI. Original file = your ISO, patch = {patch}.
  Command line:
    xdelta3 -d -s "Tokyo Mono Hara Shi - Karasu no Mori Gakuen Kitan (Japan).iso" {patch} karasu_en.iso

The patched image should be:
CRC32  {crc32}
SHA-1  {sha1}


Playing
-------
Tested in PPSSPP v1.20.4 only; not yet confirmed on a PSP or PS Vita (Adrenaline). Reports
welcome. Start from a cold boot after patching: savestates made with the
Japanese image carry the old text and code. In-game saves (memory stick) carry over fine.

What is translated: story, partner and free-time events, quests; menus, items, cards, skills,
dictionary, mail and system messages; the title screen, menus and banners drawn as graphics,
chapter cards and movies' on-screen text; the credits (staff names in Western order).
Voiced lines and songs stay Japanese audio.

Changes in v1.0.7
- Bonds screen: the relationship labels on the side lines no longer cover the character names
  or each other (written across instead of down, as English can't run vertically); with three
  characters each pair of side labels is stacked in two rows.
  Thanks to Raphixia for the report and screenshots.

Changes in v1.0.6
- Dungeon map: room names in the floor list and the map title no longer run off the panel
  (drawn in narrower letters); the "Change Depth" label no longer runs under "Back", and the
  "All Map" tab reads correctly.
- Quests: places that point at a dungeon room now use the room's map name ("Divining Room",
  "Bell Room" for the Temple Bell Room).
  Thanks to Raphixia for the report and screenshots.

Changes in v1.0.5
- Quest shop: the View Details / Report Results / Decline Quest menu no longer runs off the
  screen (now Details / Report / Decline), and the quest title bar puts spaces between its words.
- Report card, partner page: skill descriptions fit their box in two lines, and the Love /
  Friendship row fits on one line (the level formula is dropped).
- Phone glossary: entries no longer break words across lines or run into the frame.
  Thanks to Raphixia for the report and screenshots.

Changes in v1.0.4
- My Room packages: opening a package that holds a BGM track, ringtone or interior item no longer
  crashes (the Yes!! Subliminal prize in chapter 5, for one). Thanks to Raphixia for the report
  and the savestate. Load an in-game save after patching: a savestate made on an older version
  keeps the old text in memory and still crashes.

Changes in v1.0.3
- Name entry: the name fields take 6 letters (were cut at 3). Thanks to Raphixia for the report.
- Message log (SELECT during dialogue): no longer crashes on opening or scrolling with R/L, and
  the lines show as readable rows, newest at the bottom.

Known issues
- Name entry: clear the default name before typing (letters added after "Shichidai" land past
  the field). The kana pages are still there.
- Some 3D dungeon-room wall textures were checked in memory only, not on screen.
- On ARK-4 r205 and later, and on ARK-5/FasterARK builds, a game opening or creating save data can
  freeze the console and power it off. It is a known CFW bug that hits retail games too, not this
  patch: ARK-4 issue #727, FasterARK issue #1, ARK-5 issue #20. ARK-4 r200 or ARK-4 under 6.60 do
  not have it, and plugins (Category Lite, CXMB, ...) must be set to load in VSH only.


Bugs and source
---------------
Report bugs (untranslated text, typos, overflow, crashes) on the project's GitHub Issues page,
github.com/mtlgames/tokyo-mono-hara-shi-karasu-no-mori-gakuen-kitan-en. A savestate helps most.

Tokyo Mono Hara Shi: Karasu no Mori Gakuen Kitan is (c) Atlus; this project is not affiliated
with them. Do not share patched images. The translation was made with extensive AI assistance
(Claude by Anthropic). Corrections are very welcome.
