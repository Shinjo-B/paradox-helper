Give strategic advice for the current campaign state.

Steps:
1. Read `game-config.json` to get the active game, version, and `knowledge_dir`.
2. Read `games/<active_game>/status.md` to understand the campaign situation.
3. List files in `<knowledge_dir>/` and read any that look relevant to the user's question or current campaign goals. Filenames signal content — use judgment on which to load.
   - Each knowledge file has YAML front matter with `game_version`, `video_date`, `dlcs`, and `caveats`. Read these before using the file's content.
   - Weight knowledge files for **strategic intent and reasoning only** (focus path choices, priorities, general approach). Never use them as the source of truth for how a mechanic works.
   - Discount or discard a file if: its `game_version` is older than the player's version, its `dlcs` is `none` or `partial` (player has all DLCs), or its caveats indicate the content is stale. Note any discounting explicitly in your response.
4. Consider the user's question or focus: $ARGUMENTS
   - If empty, assess "what should I focus on next" based on their goals and current state.
5. **For all mechanics, use the wiki — not training data, not knowledge files.**
   - Use WebFetch on the relevant wiki page before citing any mechanic, number, or formula.
   - If the wiki page has version history or patch callouts, surface them and flag any mismatch with the player's version.
6. Structure your advice as:
   - **Immediate priority** — what to do in the next few in-game months/days
   - **Medium-term** — what to set up or work toward
   - **Watch out for** — risks or pitfalls given their current position
   - **Sources** — wiki pages consulted, and which knowledge files were used or discounted (and why)

Keep advice grounded in the actual campaign state. All DLCs are enabled — use them.
