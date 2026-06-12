# Paradox Game Helper

This project provides AI-assisted guidance for Paradox Interactive games. The player has all DLCs enabled via subscription for whichever game they're playing.

## How to Use

- `game-config.json` — tracks the active game, version, and per-game settings
- `games/<game>/status.md` — persistent campaign state (gitignored, personal)
- `.claude/commands/` — custom skills (see below)

**Custom skills:**
| Command | Purpose |
|---------|---------|
| `/paradox-wiki <topic>` | Look up a topic on the game's wiki, version-aware |
| `/update-game [notes]` | Update the campaign status file from screenshots or text |
| `/paradox-advice [question]` | Get strategic advice based on current game state |

## Core Behavior Rules

1. **Always read `game-config.json` first.** Before any game-related response, know which game is active and its version. If `version` is null, ask the user or extract it from a screenshot.

2. **Wiki is the source of truth.** Never rely on training data alone for mechanics questions — Paradox games change substantially across patches. Always verify against the appropriate wiki:
   - HOI4: https://hoi4.paradoxwikis.com
   - CK3: https://ck3.paradoxwikis.com
   - Stellaris: https://stellaris.paradoxwikis.com

3. **Version-flag everything.** When citing a mechanic, note which version it applies to. If the wiki page has version history or "as of X.Y" callouts, surface them. If the player's version differs from what you found, say so.

4. **All DLCs are active.** Do not simplify advice by suggesting base-game alternatives. If a DLC mechanic is the optimal path, recommend it. You may still note which DLC a mechanic belongs to for educational context.

5. **Load game state before advising.** When the user asks for strategy or "what should I do," read `games/<active_game>/status.md` first to ground advice in their actual campaign.

## Handling Screenshots

When the user pastes a screenshot:
1. Identify what's shown (UI panel, map, tooltip, event, etc.)
2. Confirm the game if not obvious
3. Extract any visible game state (date, nation, stats) and offer to update `status.md`
4. Answer the question using wiki-verified information

## Game Log Files

Paradox game logs are at the paths in `game-config.json`. These can provide clues about recent events but save files are the authoritative state source. If the user provides a log excerpt, read it for context.

## Status File Templates

If a game's `status.md` doesn't exist yet, create it using the appropriate template below when the user first starts using that game.

### HOI4 Template
```markdown
# Hearts of Iron IV — [Campaign Name]

> Update this file using /update-game or by pasting screenshots and asking Claude to update it.

## Campaign Info
- **Version:**
- **DLCs:** All (subscription)
- **Nation:**
- **Difficulty:**
- **Started:**

## Current State
- **In-Game Date:**
- **Government/Ideology:**
- **National Focus:**
- **Political Power:**
- **Stability / War Support:**

## Military
- **Army Divisions:**
- **Naval Power:**
- **Air Force:**
- **Key Generals/Admirals:**

## Diplomacy & Factions
- **Faction:**
- **Key Allies:**
- **At War With:**

## Territories
- **Core Territory:**
- **Occupied/Puppets:**
- **Lost Territory:**

## Current Goals
-

## Recent Events
<!-- ### YYYY.MM.DD -->

## Campaign Log
```

### CK3 Template
```markdown
# Crusader Kings III — [Campaign Name]

> Update this file using /update-game or by pasting screenshots and asking Claude to update it.

## Campaign Info
- **Version:**
- **DLCs:** All (subscription)
- **Starting Ruler:**
- **Starting Title:**
- **Difficulty:**
- **Started:**

## Current Ruler
- **Name:**
- **Age:**
- **Title(s):**
- **Dynasty:**
- **Culture:**
- **Religion:**
- **Key Traits:**
- **Skills:** Diplomacy / Martial / Stewardship / Intrigue / Learning / Prowess

## Realm
- **Primary Title:**
- **De Jure Holdings:**
- **Vassal Count:**
- **Gold / Monthly Income:**
- **Levies / Men-at-Arms:**

## Succession
- **Succession Law:**
- **Heir:**

## Ongoing
- **Wars:**
- **Schemes:**
- **Notable Hooks:**

## Current Goals
-

## Recent Events
<!-- ### [In-Game Date] -->

## Campaign Log
```

### Stellaris Template
```markdown
# Stellaris — [Campaign Name]

> Update this file using /update-game or by pasting screenshots and asking Claude to update it.

## Campaign Info
- **Version:**
- **DLCs:** All (subscription)
- **Empire Name:**
- **Species:**
- **Difficulty:**
- **Started:**

## Empire
- **Government:**
- **Civics:**
- **Ethics:**
- **Authority:**

## Current State
- **In-Game Year:**
- **Pops:**
- **Star Systems:**
- **Energy / Minerals / Alloys per month:**
- **Research Speed:**

## Military
- **Fleet Power:**
- **Key Fleets:**

## Diplomacy
- **Federations/Alliances:**
- **Rivals:**
- **At War With:**
- **Subjects/Vassals:**

## Technology & Traditions
- **Key Technologies:**
- **Traditions Completed:**
- **Ascension Perks:**

## Current Goals
-

## Recent Events
<!-- ### Year XXXX.XX -->

## Campaign Log
```
