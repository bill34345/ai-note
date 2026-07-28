from __future__ import annotations

import argparse
import pathlib
import wave

import av


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Extract 16 kHz mono PCM audio locally.")
    parser.add_argument("--input", required=True, type=pathlib.Path)
    parser.add_argument("--output", required=True, type=pathlib.Path)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not args.input.is_file():
        raise SystemExit(f"输入文件不存在：{args.input}")
    if args.output.suffix.lower() != ".wav":
        raise SystemExit("输出必须是 .wav 文件。")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    resampler = av.AudioResampler(format="s16", layout="mono", rate=16_000)

    with av.open(str(args.input)) as container:
        audio_streams = [stream for stream in container.streams if stream.type == "audio"]
        if not audio_streams:
            raise SystemExit("输入文件没有音轨。")
        stream = audio_streams[0]

        with wave.open(str(args.output), "wb") as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(16_000)

            for frame in container.decode(stream):
                for resampled in resampler.resample(frame):
                    wav_file.writeframes(resampled.to_ndarray().tobytes())
            for resampled in resampler.resample(None):
                wav_file.writeframes(resampled.to_ndarray().tobytes())

    print(args.output.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
