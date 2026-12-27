#!/usr/bin/env bash
# Session start: finds the story-video kit (kit_karakter, kit_latar, kit_property, kit_move),
# which is not part of this plugin, and exports its folder as STORY_VIDEO_KIT.
# Looks in: $STORY_VIDEO_KIT, <project>/story-video-kit, a story-video-kit next to the project,
# then $STORY_VIDEO_HOME (default ~/.story-video). Says nothing when there is no kit:
# most sessions make no videos, and the engine explains it when one is needed.
set -u
root="${CLAUDE_PROJECT_DIR:-$PWD}"

for d in "${STORY_VIDEO_KIT:-}" "$root/story-video-kit" "$(dirname "$root")/story-video-kit" \
         "${STORY_VIDEO_HOME:-$HOME/.story-video}"; do
  [ -n "$d" ] || continue
  n=0
  for f in "$d"/kit_karakter/*.py "$d"/kit_latar/*.py "$d"/kit_property/*.py "$d"/kit_move/*.py; do
    [ -f "$f" ] && n=$((n + 1))
  done
  [ "$n" -gt 0 ] || continue
  d="$(cd "$d" && pwd)" || continue
  [ -n "${CLAUDE_ENV_FILE:-}" ] && printf 'export STORY_VIDEO_KIT=%q\n' "$d" >> "$CLAUDE_ENV_FILE"
  echo "story-video kit: $d ($n parts)"
  exit 0
done
exit 0
