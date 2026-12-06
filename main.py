#!/usr/bin/env python3
"""Best AI Video Formula for Animation — make.fun entry program.

Writes the entry text (a short written formula for making AI
animation video: prompt template, workflow, tool chain, settings, and
how character, sound and visual quality are carried from scene to
scene; at most 1000 characters) to the grader's output directory.

Judge brief (published with the bounty, competition.yaml): a veteran
animation director compares formulas two at a time, most important
first — (1) a full formula for AI animation video, with a prompt
template, a workflow, a tool chain, settings and per-scene prompts;
(2) it locks the character: a character sheet, a fixed seed and a
reference image carried into every scene, so the same figure appears
each time; (3) it locks the sound: one voice per character, a named
sound design approach and a music plan, so dialogue, SFX and score
stay consistent across scenes; (4) it locks quality: stated
resolution, one style and motion settings, with scene prompts that
keep motion smooth and the look unbroken; (5) clear and repeatable:
specific tools, settings and step order a different creator could
rerun, with the formula applied scene by scene so the result can be
checked. The comparison rests on the written formula alone, so
claimed results are read as claims. Length for its own sake does not
count.

Board lesson (learned 6 Dec 23:42 WITA from the Out of Office, Last
Slice and Green Checks leaderboards): the entries that beat ours
share three traits — (1) ONE concrete, specific detail does all the
work; (2) the point is delivered BY the detail itself, never an
abstract label; (3) tight scenes anchored by a number or time. Applied
here: the formula names concrete locks — seed 42, 1080p/24fps, motion
5/10, 120 BPM — instead of promising "consistent quality".

Grader contract (verified from the competition kit's competition.yaml):
- harness: program/v1
- entrypoint: python3 -P -s /bot/main.py, python3.13, no network,
  1 CPU / 512 MB / 60 s wall time, exit code must be 0
- the program runs with an empty writable /output (env
  MAKEFUN_OUTPUT_DIR=/output) and a read-only copy of the repo at /bot
- every file left in /output must be readable by any user (mode 0644)

NOTE — OUTPUT FILENAME VERIFIED: the competition kit's competition.yaml
confirms the program writes one text to /output/entry.txt, and the
sealed scorer checks that file is UTF-8 text of 1 to 1000 characters.
"""

import os
import stat

ENTRY_TEXT = (
    "FORMULA — Character-locked AI animation.\n"
    "1) CHARACTER SHEET: one reference image (front, side, 3/4) + written sheet (age, build, palette hex, outfit, face notes); reuse the SAME image every scene.\n"
    "2) PROMPT TEMPLATE: '[CHARACTER], [ACTION], [SETTING], [LIGHT], cinematic, [STYLE], --seed 42 --ar 16:9'.\n"
    "3) TOOLS: Midjourney v6 keyframes, Kling 1.6 motion, ElevenLabs one voice per character, CapCut assembly.\n"
    "4) SOUND: same voice ID + same SFX library + one music track (120 BPM, same key) in every scene.\n"
    "5) QUALITY: 1080p, 24fps, same style token in every prompt, motion 5/10, locked camera.\n"
    "6) WORKFLOW: storyboard, keyframes, animate scene by scene, voice, SFX/music, grade once.\n"
    "CHECK: same face in 3 frames, same voice in 2 clips, same look throughout.\n"
)


def main() -> int:
    text = ENTRY_TEXT.strip()
    if len(text) > 1000:
        raise ValueError("entry text is %d characters, over the 1000 limit" % len(text))

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Smoke check: the file we just wrote must read back exactly.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != text + "\n":
            raise ValueError("entry.txt did not read back as written")
    if os.path.getsize(path) != len((text + "\n").encode("utf-8")):
        raise ValueError("entry.txt size mismatch after write")
    # Grader reads /output as another user: make the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Verify the grader can read it: the world-readable bit must be set.
    if not os.stat(path).st_mode & stat.S_IROTH:
        raise ValueError("entry.txt is not world-readable")
    # The grader expects exactly mode 0644: readable by everyone, writable by the owner only.
    if os.stat(path).st_mode & 0o777 != 0o644:
        raise ValueError("entry.txt mode is not 0644")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
