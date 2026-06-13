#!/usr/bin/env python3
"""Fetch a YouTube transcript and save it to the appropriate knowledge directory."""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

try:
    from youtube_transcript_api import YouTubeTranscriptApi
except ImportError:
    print("Missing dependency: pip install youtube-transcript-api")
    sys.exit(1)


def extract_video_id(url_or_id: str) -> str:
    match = re.search(r"(?:v=|youtu\.be/)([a-zA-Z0-9_-]{11})", url_or_id)
    return match.group(1) if match else url_or_id


def fetch_video_date(url: str) -> str:
    """Try to get upload date via yt-dlp. Returns YYYY-MM-DD or 'unknown'."""
    try:
        result = subprocess.run(
            ["yt-dlp", "--dump-json", "--no-playlist", url],
            capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0:
            meta = json.loads(result.stdout)
            raw = meta.get("upload_date", "")  # YYYYMMDD
            if raw and len(raw) == 8:
                return f"{raw[:4]}-{raw[4:6]}-{raw[6:]}"
    except (FileNotFoundError, subprocess.TimeoutExpired, json.JSONDecodeError):
        pass
    return "unknown"


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def wrap_text(text: str, width: int = 100) -> str:
    words = text.split()
    lines, line = [], []
    for word in words:
        line.append(word)
        if sum(len(w) + 1 for w in line) > width:
            lines.append(" ".join(line))
            line = []
    if line:
        lines.append(" ".join(line))
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Fetch a YouTube transcript into the knowledge base.")
    parser.add_argument("game", help="Game key: hoi4 | ck3 | stellaris")
    parser.add_argument("url", help="YouTube URL or video ID")
    parser.add_argument("name", nargs="?", help="Output filename slug (e.g. italy-focus-tree)")
    parser.add_argument("--game-version", default="unknown", help="Game version the video targets (e.g. 1.14)")
    parser.add_argument("--video-date", default="unknown", help="Approximate video publication date (e.g. 2023-06)")
    parser.add_argument("--dlcs", default="unknown", help="DLC status in the video: all | none | partial | unknown")
    parser.add_argument("--caveat", action="append", dest="caveats", default=[], metavar="TEXT",
                        help="Known limitation (repeatable, e.g. --caveat 'No DLCs enabled')")
    args = parser.parse_args()

    config_path = Path(__file__).parent / "game-config.json"
    config = json.loads(config_path.read_text())

    if args.game not in config["games"]:
        print(f"Unknown game '{args.game}'. Valid options: {', '.join(config['games'])}")
        sys.exit(1)

    knowledge_dir = Path(__file__).parent / config["games"][args.game]["knowledge_dir"]
    knowledge_dir.mkdir(parents=True, exist_ok=True)

    video_id = extract_video_id(args.url)
    output_name = args.name or f"video-{video_id}"
    filename = slugify(output_name) + ".md"
    out_path = knowledge_dir / filename

    video_date = args.video_date if args.video_date != "unknown" else fetch_video_date(args.url)
    if video_date != "unknown":
        print(f"Video date: {video_date}")
    else:
        print("Video date: unknown (yt-dlp not available or failed)")

    print(f"Fetching transcript for video: {video_id}")
    transcript_data = YouTubeTranscriptApi().fetch(video_id)
    transcript_text = " ".join(s.text for s in transcript_data)

    caveat_lines = "\n".join(f"  - {c}" for c in args.caveats) if args.caveats else "  - none noted"

    front_matter = (
        f"---\n"
        f"source: https://www.youtube.com/watch?v={video_id}\n"
        f"game: {config['games'][args.game]['name']}\n"
        f"game_version: \"{args.game_version}\"\n"
        f"video_date: \"{video_date}\"\n"
        f"dlcs: \"{args.dlcs}\"\n"
        f"caveats:\n{caveat_lines}\n"
        f"---\n\n"
    )

    out_path.write_text(
        front_matter
        + f"# {output_name}\n\n"
        + f"## Transcript\n\n"
        + wrap_text(transcript_text)
        + "\n"
    )

    print(f"Saved to {out_path}")


if __name__ == "__main__":
    main()
