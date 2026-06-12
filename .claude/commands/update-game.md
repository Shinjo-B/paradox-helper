Update the campaign status file with new information from screenshots, text, or game events.

Steps:
1. Read `game-config.json` to get the active game, version, and status_file path.
2. Check if the status file exists. If not, create it using the appropriate template from CLAUDE.md.
3. Read the current status file.
4. Parse what the user has provided ($ARGUMENTS plus any images in the conversation):
   - Screenshots: extract visible stats, date, nation info, events, tooltips
   - Text descriptions: parse game events, battles, decisions, diplomatic changes
5. Update the status file:
   - Overwrite "Current State" and relevant sections with new values
   - If a version number is visible and not yet set, update it in both status.md and game-config.json
   - Append a new entry to "Recent Events" with the in-game date and a concise summary
   - Add a one-line entry to "Campaign Log" for significant milestones (wars declared/won, major territory changes, ruler deaths, etc.)
6. Write the updated file and confirm what changed.

If $ARGUMENTS is empty and no images are provided, ask the user what happened or what they want to record.
