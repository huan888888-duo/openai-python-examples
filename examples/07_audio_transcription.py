"""07 音频转写：把音频文件转写为文字（Whisper）。

使用前请准备一个音频文件（mp3 / wav / m4a 等），并在运行时把路径
作为参数传入，或直接修改下面的 ``AUDIO_PATH``。

运行：
    python examples/07_audio_transcription.py path/to/audio.mp3
"""

import sys
from pathlib import Path

from helpers.client import get_client

TRANSCRIBE_MODEL = "whisper-1"


def transcribe(audio_path: Path) -> str:
    client = get_client()
    with audio_path.open("rb") as audio_file:
        transcript = client.audio.transcriptions.create(
            model=TRANSCRIBE_MODEL,
            file=audio_file,
            language="zh",  # 可选，指定语言可提升准确度
            response_format="text",
        )
    # response_format 为 text 时，返回值直接是字符串
    return transcript if isinstance(transcript, str) else transcript.text


def main() -> None:
    if len(sys.argv) > 1:
        audio_path = Path(sys.argv[1])
    else:
        audio_path = Path("audio.mp3")

    if not audio_path.exists():
        print(f"未找到音频文件：{audio_path}")
        print("请把音频路径作为命令行参数传入，例如：")
        print("  python examples/07_audio_transcription.py demo.mp3")
        return

    result = transcribe(audio_path)
    print("转写结果：")
    print(result)


if __name__ == "__main__":
    main()
