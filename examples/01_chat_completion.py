"""01 基础对话：一次性问答。

运行：
    python examples/01_chat_completion.py
"""

from helpers.client import default_model, get_client


def main() -> None:
    client = get_client()

    response = client.chat.completions.create(
        model=default_model(),
        messages=[
            {"role": "system", "content": "你是一个简洁、友好的中文助手。"},
            {"role": "user", "content": "用一句话介绍你自己。"},
        ],
        temperature=0.7,
    )

    message = response.choices[0].message
    print(message.content)

    # 如需查看 token 用量，可取消下面注释：
    # print("usage:", response.usage)


if __name__ == "__main__":
    main()
