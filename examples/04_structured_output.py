"""04 结构化输出：用 JSON Schema 约束模型返回格式。

要求模型把书籍信息输出为固定结构（标题、作者、年份、标签），
并用 ``pydantic`` 校验。如果未安装 pydantic，可直接读取 ``model_dump()``。

运行：
    python examples/04_structured_output.py
"""

from helpers.client import default_model, get_client

# 输出结构的 JSON Schema
BOOK_SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string", "description": "书名"},
        "author": {"type": "string", "description": "作者"},
        "year": {"type": "integer", "description": "出版年份"},
        "tags": {
            "type": "array",
            "items": {"type": "string"},
            "description": "主题标签",
        },
    },
    "required": ["title", "author", "year", "tags"],
    "additionalProperties": False,
}


def main() -> None:
    client = get_client()

    response = client.chat.completions.create(
        model=default_model(),
        messages=[
            {"role": "user", "content": "请介绍《活着》这本书，按指定结构输出。"},
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "book_info",
                "schema": BOOK_SCHEMA,
                "strict": True,
            },
        },
    )

    content = response.choices[0].message.content
    print(content)

    # 解析为结构化数据
    import json

    book = json.loads(content)
    print("\n解析结果：")
    print(f"书名：{book['title']}")
    print(f"作者：{book['author']}")
    print(f"年份：{book['year']}")
    print(f"标签：{', '.join(book['tags'])}")


if __name__ == "__main__":
    main()
