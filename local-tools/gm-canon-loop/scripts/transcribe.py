from __future__ import annotations

import argparse
import csv
import json
import pathlib
from typing import Iterable

from faster_whisper import WhisperModel


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Local Mandarin transcription with timestamps.")
    parser.add_argument("--input", required=True, type=pathlib.Path)
    parser.add_argument("--output", required=True, type=pathlib.Path)
    parser.add_argument("--glossary", type=pathlib.Path)
    parser.add_argument("--model", default="small")
    parser.add_argument("--language", default="zh")
    parser.add_argument("--device", default="cpu", choices=("cpu", "cuda"))
    parser.add_argument("--compute-type", default="int8")
    parser.add_argument("--beam-size", default=5, type=int)
    return parser.parse_args()


def timestamp(seconds: float) -> str:
    milliseconds = round(seconds * 1000)
    hours, remainder = divmod(milliseconds, 3_600_000)
    minutes, remainder = divmod(remainder, 60_000)
    secs, millis = divmod(remainder, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}.{millis:03d}"


def read_glossary(path: pathlib.Path | None) -> list[str]:
    if path is None:
        return []
    if not path.is_file():
        raise SystemExit(f"专名词表不存在：{path}")

    terms: list[str] = []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            canonical = (row.get("canonical") or "").strip()
            if canonical:
                terms.append(canonical)
            aliases = (row.get("aliases") or "").split("|")
            terms.extend(alias.strip() for alias in aliases if alias.strip())
    return list(dict.fromkeys(terms))


def serialize_words(words: Iterable[object] | None) -> list[dict[str, object]]:
    if not words:
        return []
    return [
        {
            "start_s": round(float(word.start), 3),
            "end_s": round(float(word.end), 3),
            "text": word.word,
            "probability": round(float(word.probability), 4),
        }
        for word in words
    ]


def main() -> int:
    args = parse_args()
    if not args.input.is_file():
        raise SystemExit(f"输入文件不存在：{args.input}")

    terms = read_glossary(args.glossary)
    prompt = "以下是本次跑团可能出现的专名：" + "、".join(terms) if terms else None
    hotwords = " ".join(terms) if terms else None

    model = WhisperModel(
        args.model,
        device=args.device,
        compute_type=args.compute_type,
        cpu_threads=0,
    )
    segments, info = model.transcribe(
        str(args.input),
        language=args.language,
        task="transcribe",
        beam_size=args.beam_size,
        word_timestamps=True,
        vad_filter=True,
        vad_parameters={"min_silence_duration_ms": 500, "speech_pad_ms": 250},
        initial_prompt=prompt,
        hotwords=hotwords,
        condition_on_previous_text=True,
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="\n") as handle:
        for index, segment in enumerate(segments, start=1):
            row = {
                "segment_id": f"seg-{index:06d}",
                "start_s": round(segment.start, 3),
                "end_s": round(segment.end, 3),
                "ts_start": timestamp(segment.start),
                "ts_end": timestamp(segment.end),
                "speaker": "UNKNOWN",
                "text": segment.text.strip(),
                "avg_logprob": round(segment.avg_logprob, 4),
                "no_speech_probability": round(segment.no_speech_prob, 4),
                "words": serialize_words(segment.words),
            }
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")

    metadata = {
        "language": info.language,
        "language_probability": info.language_probability,
        "duration_s": info.duration,
        "duration_after_vad_s": info.duration_after_vad,
        "model": args.model,
        "device": args.device,
        "compute_type": args.compute_type,
        "glossary_term_count": len(terms),
    }
    metadata_path = args.output.with_suffix(".metadata.json")
    metadata_path.write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(args.output.resolve())
    print(metadata_path.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
