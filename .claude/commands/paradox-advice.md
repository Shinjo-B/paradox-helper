Give strategic advice for the current campaign state.

Steps:
1. Read `game-config.json` to get the active game and version.
2. Read `games/<active_game>/status.md` to understand the campaign situation.
3. Consider the user's question or focus: $ARGUMENTS
   - If empty, assess "what should I focus on next" based on their goals and current state.
4. For any mechanics you reference in your advice: verify against the wiki before recommending.
   - Use WebFetch on the relevant wiki page if uncertain about how something works at their version.
5. Structure your advice as:
   - **Immediate priority** — what to do in the next few in-game months/days
   - **Medium-term** — what to set up or work toward
   - **Watch out for** — risks or pitfalls given their current position
   - **Wiki refs** — links to any pages you consulted

Keep advice grounded in the actual campaign state. All DLCs are enabled — use them.
