"""03 工具调用（Function Calling）：由模型决定是否调用本地工具。

示例中定义了一个 ``get_weather`` 工具（模拟实现，返回假数据）。
模型会根据用户提问判断是否需要调用工具，调用后把结果汇总成自然语言回复。

运行：
    python examples/03_tool_calling.py
"""

import json
from typing import Any

from helpers.client import default_model, get_client

# 1. 定义工具的 JSON Schema
TOOLS: list[dict[str, Any]] = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "查询指定城市的当前天气",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "城市名称，例如：北京、上海、昆明",
                    },
                    "unit": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit"],
                        "description": "温度单位，默认摄氏度",
                    },
                },
                "required": ["city"],
            },
        },
    }
]


def get_weather(city: str, unit: str = "celsius") -> dict[str, Any]:
    """模拟的天气查询接口。实际项目中替换为真实天气 API。"""
    # 这里用确定性的假数据演示，避免依赖外部服务
    fake_temperature = {"北京": -2, "上海": 8, "昆明": 16}.get(city, 12)
    if unit == "fahrenheit":
        fake_temperature = round(fake_temperature * 9 / 5 + 32, 1)
    return {
        "city": city,
        "temperature": fake_temperature,
        "unit": unit,
        "condition": "多云",
    }


def main() -> None:
    client = get_client()
    user_question = "昆明今天天气怎么样？"

    messages = [
        {"role": "system", "content": "你是天气助手，需要查询天气时调用工具。"},
        {"role": "user", "content": user_question},
    ]

    # 第一轮：让模型判断是否需要调用工具
    response = client.chat.completions.create(
        model=default_model(),
        messages=messages,
        tools=TOOLS,
        tool_choice="auto",
    )
    choice = response.choices[0]
    message = choice.message

    # 模型要求调用工具
    if message.tool_calls:
        # 把模型的工具调用请求追加到对话历史中
        messages.append(message.model_dump(exclude_none=True))

        for tool_call in message.tool_calls:
            name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)

            if name == "get_weather":
                result = get_weather(**arguments)
            else:
                result = {"error": f"未知工具：{name}"}

            # 把工具执行结果回传给模型
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(result, ensure_ascii=False),
                }
            )

        # 第二轮：模型基于工具结果生成最终回复
        final_response = client.chat.completions.create(
            model=default_model(),
            messages=messages,
            tools=TOOLS,
        )
        print(final_response.choices[0].message.content)
    else:
        # 不需要工具，直接回复
        print(message.content)


if __name__ == "__main__":
    main()
