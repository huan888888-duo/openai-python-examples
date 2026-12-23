"""02 流式输出：逐 token 打印回复。

适合在命令行或聊天界面中实现“边生成边显示”的效果。

运行：
    python examples/02_streaming_chat.py
"""

from helpers.client import default_model, get_client


def main() -> None:
    client = get_client()

    stream = client.chat.completions.create(
        model=default_model(),
        messages=[
            {"role": "user", "content": "写一段 100 字左右的春日随笔。"},
        ],
        stream=True,
    )

    for chunk in stream:
        delta = chunk.choices[0].delta
        if delta.content:
            print(delta.content, end="", flush=True)
    print()


if __name__ == "__main__":
    main()
