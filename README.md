# openai-python-examples

基于官方 [OpenAI Python SDK](https://github.com/openai/openai-python)（`openai` 包）的实用示例集合，覆盖日常开发中最常用的能力。每个示例都是独立可运行的脚本，按场景分类，方便直接复制到自己的项目中。

## 目录

| 示例 | 文件 | 说明 |
| --- | --- | --- |
| 基础对话 | `examples/01_chat_completion.py` | 一次性问答，读取系统提示词与用户消息 |
| 流式输出 | `examples/02_streaming_chat.py` | 逐 token 流式打印回复，适合聊天界面 |
| 工具调用（Function Calling） | `examples/03_tool_calling.py` | 定义天气查询工具，由模型决定是否调用并汇总结果 |
| 结构化输出 | `examples/04_structured_output.py` | 使用 JSON Schema 约束模型返回结构化数据 |
| 多模态：图文理解 | `examples/05_vision.py` | 传入图片 URL，让模型描述图片内容 |
| Embedding | `examples/06_embedding.py` | 生成文本向量，计算两段文本的相似度 |
| 音频转写 | `examples/07_audio_transcription.py` | 将音频文件转写为文字（Whisper） |

## 环境要求

- Python 3.9+
- 一个 OpenAI API Key（在 [OpenAI 平台](https://platform.openai.com/api-keys) 获取）

## 快速开始

1. 克隆仓库：

   ```bash
   git clone https://github.com/huan888888-duo/openai-python-examples.git
   cd openai-python-examples
   ```

2. 安装依赖：

   ```bash
   pip install -r requirements.txt
   ```

3. 复制环境变量文件并填入你的 API Key：

   ```bash
   cp .env.example .env
   # 编辑 .env，设置 OPENAI_API_KEY=sk-xxxx
   ```

4. 运行任意示例：

   ```bash
   python examples/01_chat_completion.py
   ```

## 配置说明

所有示例统一从环境变量读取配置，优先使用 `.env` 文件（通过 `python-dotenv` 加载）。支持的变量：

| 变量 | 必填 | 说明 |
| --- | --- | --- |
| `OPENAI_API_KEY` | 是 | OpenAI API Key |
| `OPENAI_BASE_URL` | 否 | 自定义接口地址，兼容第三方 OpenAI 协议网关 |
| `OPENAI_MODEL` | 否 | 默认使用的模型名，默认 `gpt-4o-mini` |

### 使用第三方兼容网关

如果通过代理或兼容服务访问，在 `.env` 中设置：

```env
OPENAI_BASE_URL=https://your-gateway.example.com/v1
OPENAI_API_KEY=sk-xxxx
```

示例代码内部使用 `OpenAI()` 客户端，会自动读取 `OPENAI_API_KEY` 与 `OPENAI_BASE_URL`。

## 项目结构

```
openai-python-examples/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
└── examples/
    ├── helpers/
    │   ├── __init__.py
    │   └── client.py      # 统一的客户端构造与模型配置
    ├── 01_chat_completion.py
    ├── 02_streaming_chat.py
    ├── 03_tool_calling.py
    ├── 04_structured_output.py
    ├── 05_vision.py
    ├── 06_embedding.py
    └── 07_audio_transcription.py
```

## 注意事项

- 示例中的模型名（如 `gpt-4o-mini`、`gpt-4o`、`whisper-1`、`text-embedding-3-small`）请根据你账号实际可用的模型调整。
- 不要把真实的 API Key 提交到仓库；`.env` 已在 `.gitignore` 中排除。
- 调用 API 会产生费用，请留意用量。

## 参考

- [OpenAI API 文档](https://platform.openai.com/docs)
- [openai-python 仓库](https://github.com/openai/openai-python)
- [Python SDK 使用指南](https://platform.openai.com/docs/api-reference?lang=python)
