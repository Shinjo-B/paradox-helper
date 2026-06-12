Look up "$ARGUMENTS" in the wiki for the active Paradox game.

Steps:
1. Read `game-config.json` to get the active game, its version, and its wiki_base URL.
2. Search the wiki for: $ARGUMENTS
   - Use WebSearch targeting the game's wiki domain (e.g., site:hoi4.paradoxwikis.com)
   - Fetch the most relevant page(s) with WebFetch
3. Summarize the key information clearly, including:
   - How the mechanic works at the player's current version
   - Any version-specific changes or notes (flag if the page info may not match their version)
   - Which DLC is required (note it for context, even though player has all DLCs)
   - Practical tips relevant to the player's game state if `games/<game>/status.md` is available
4. Provide the direct wiki URL for the page(s) you referenced.

If $ARGUMENTS is empty, ask the user what they want to look up.
