"""统一的 OpenAI 客户端构造与默认模型配置。

所有示例都通过 ``get_client()`` 获取客户端，通过 ``default_model()`` 读取
默认模型，便于集中切换 SDK 版本、网关地址和模型名。
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

# 加载项目根目录下的 .env（如果存在）
load_dotenv()


def get_client() -> OpenAI:
    """构造一个 OpenAI 客户端。

    SDK 会自动读取环境变量 ``OPENAI_API_KEY`` 和 ``OPENAI_BASE_URL``；
    这里显式传入，行为更清晰，也方便在需要时覆盖。
    """
    return OpenAI(
        api_key=os.environ.get("OPENAI_API_KEY"),
        base_url=os.environ.get("OPENAI_BASE_URL") or None,
    )


def default_model() -> str:
    """返回默认对话模型名，可通过环境变量 ``OPENAI_MODEL`` 覆盖。"""
    return os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
