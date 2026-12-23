"""05 多模态：图文理解（Vision）。

传入一张图片 URL，让模型描述图片内容。也可以把本地图片转成
base64 data URL 传入（参见文件末尾注释）。

运行：
    python examples/05_vision.py
"""

from helpers.client import default_model, get_client

# 示例图片（OpenAI 官方示例图）
IMAGE_URL = "https://upload.wikimedia.org/wikipedia/commons/thumb/d/dd/Gfp-wisconsin-madison-the-nature-boardwalk.jpg/1280px-Gfp-wisconsin-madison-the-nature-boardwalk.jpg"


def main() -> None:
    client = get_client()

    response = client.chat.completions.create(
        model=default_model(),
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "请详细描述这张图片里有什么。"},
                    {
                        "type": "image_url",
                        "image_url": {"url": IMAGE_URL},
                    },
                ],
            }
        ],
    )

    print(response.choices[0].message.content)

    # 本地图片写法（把图片转成 base64 data URL）：
    # import base64
    # from pathlib import Path
    #
    # image_path = Path("example.jpg")
    # b64 = base64.b64encode(image_path.read_bytes()).decode()
    # data_url = f"data:image/jpeg;base64,{b64}"
    # 然后在 image_url 中使用 {"url": data_url}


if __name__ == "__main__":
    main()
