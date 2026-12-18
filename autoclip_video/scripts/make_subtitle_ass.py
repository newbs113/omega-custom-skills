#!/usr/bin/env python3
"""Buat layer ASS model subtitle default Joe dari cue JSON.

Format input:
[
  {"start": 0.48, "end": 3.44, "text": "Ini dia nih, panik!"}
]
atau:
{"cues": [...], "credit": "yt: Nama Kreator", "duration": 21.9}

Model default: Poppins ExtraBold 84 px pada canvas 1080x1920, putih kapital,
dua baris per blok frasa (target 6-8 kata), tanpa tanda baca, tanpa
karaoke/highlight per kata, tanpa background box, posisi atas blok y=1308.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

HEADER = """[Script Info]
Title: Model subtitle default Joe
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Subtitle,Poppins ExtraBold,84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0.5,0,1,2,0,8,90,90,0,1
Style: Credit,Noto Sans,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,2,0,2,60,60,58,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def timestamp(seconds: float) -> str:
    seconds = max(0.0, float(seconds))
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = seconds % 60
    return f"{hours}:{minutes:02d}:{secs:05.2f}"


def clean_words(text: str) -> list[str]:
    text = re.sub(r"\{[^}]*\}", " ", str(text))
    text = text.replace("\\N", " ").replace("\n", " ")
    words = re.findall(r"[0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:[-'][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)?", text)
    return [word.upper() for word in words]


def two_lines(words: list[str]) -> str:
    if len(words) <= 4:
        # Tetap dua baris untuk blok pendek, kecuali satu kata.
        if len(words) == 1:
            return words[0]
        split = math.ceil(len(words) / 2)
    else:
        split = math.ceil(len(words) / 2)
    return " ".join(words[:split]) + r"\N" + " ".join(words[split:])


def chunk_cue(start: float, end: float, words: list[str]) -> list[tuple[float, float, list[str]]]:
    if not words or end <= start:
        return []
    blocks = [words[i : i + 8] for i in range(0, len(words), 8)]
    total_words = len(words)
    cursor = start
    result: list[tuple[float, float, list[str]]] = []
    for index, block in enumerate(blocks):
        if index == len(blocks) - 1:
            block_end = end
        else:
            block_end = cursor + (end - start) * (len(block) / total_words)
        result.append((cursor, block_end, block))
        cursor = block_end
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="File JSON cue, atau - untuk stdin")
    parser.add_argument("output", help="File .ass keluaran")
    parser.add_argument("--credit", help="Teks kredit sumber di dalam video")
    parser.add_argument("--duration", type=float, help="Durasi kredit; default akhir cue terakhir")
    args = parser.parse_args()

    raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
    data = json.loads(raw)
    if isinstance(data, dict):
        cues = data.get("cues", [])
        credit = args.credit or data.get("credit")
        duration = args.duration or data.get("duration")
    else:
        cues = data
        credit = args.credit
        duration = args.duration

    events: list[str] = []
    last_end = 0.0
    for cue in cues:
        start = float(cue["start"])
        end = float(cue["end"])
        last_end = max(last_end, end)
        for block_start, block_end, words in chunk_cue(start, end, clean_words(cue.get("text", ""))):
            events.append(
                "Dialogue: 0,"
                f"{timestamp(block_start)},{timestamp(block_end)},Subtitle,,0,0,0,,"
                r"{\an8\pos(540,1308)\fad(40,40)}"
                + two_lines(words)
            )

    if credit:
        credit_end = float(duration or last_end)
        safe_credit = str(credit).replace("\n", " ").replace("{", "").replace("}", "")
        events.append(
            f"Dialogue: 1,{timestamp(0)},{timestamp(credit_end)},Credit,,0,0,0,,{safe_credit}"
        )

    Path(args.output).write_text(HEADER + "\n".join(events) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
