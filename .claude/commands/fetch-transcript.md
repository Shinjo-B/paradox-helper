Fetch a YouTube transcript and save it to a game's knowledge directory.

Steps:
1. Read `game-config.json` to get all available games, the active game, and each game's `wiki_base`.
2. Use the AskUserQuestion tool to ask: "Which game is this for?" — one option per game using its display name, marking the active one as "(active)". Single-select.
3. After the user answers, ask in plain text for the remaining details in one message:
   ```
   Please provide:
   1. YouTube URL
   2. File name slug (e.g. `italy-focus-tree`)
   3. DLC status shown in the video: `all`, `none`, `partial`, or `unknown`
   4. Any caveats worth noting (e.g. "pre-supply-rework", "no DLCs") — one per line, or "none"
   ```
   (Do not ask for version or date — these are fetched automatically.)
4. Wait for the user's reply, then parse the answers.
5. Run the fetch script via Bash (omit --caveat if none given):
   ```
   python3 fetch-transcript.py <game> <url> <name> \
     --dlcs "<dlc-status>" \
     --caveat "<caveat1>" \
     --caveat "<caveat2>"
   ```
   The script will print the video date it retrieved (or "unknown" if yt-dlp is unavailable).
6. If a video date was retrieved, look up the game's patch history to infer the version current at that date:
   - HOI4: `<wiki_base>/Patches`
   - CK3: `<wiki_base>/Patches`
   - Stellaris: `<wiki_base>/Patches`
   Use WebFetch on that page, find the patch whose release date is closest to (but not after) the video date, and note the version number. Then re-run the script adding `--game-version "<version>"` to write the correct value into the front matter. If the date is unknown or the wiki lookup is inconclusive, leave `game_version` as "unknown".
7. Confirm what was saved: show the file path and the front matter block so the user can verify the metadata.
8. If the fetch fails (private video, no captions, etc.), report the error clearly and suggest alternatives (manual paste, different video).
