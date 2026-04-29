# 多Agent无人机行业运营自动化系统

这是一个可直接运行的 MVP 项目，包含：
- 多 Agent 协同
- 运营/销售/内容/方案/反馈 五类 Agent
- 简易知识库检索（RAG）
- 对话记忆
- FastAPI 接口
- 企业微信 Webhook 入口（示例）

## 功能说明
- `/run`：输入用户需求，返回场景分析、内容建议、销售回复和解决方案
- `/wecom`：企业微信消息入口（示例格式）
- `/health`：健康检查

## 运行方式

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 配置环境变量
复制 `.env.example` 为 `.env`，然后填写你的 OpenAI API Key。

### 3. 启动服务
```bash
uvicorn app:app --reload
```

### 4. 打开接口文档
```text
http://127.0.0.1:8000/docs
```

## 接口示例

### POST /run
请求体：
```json
{
  "user_id": "u1001",
  "query": "客户想了解山区吊运无人机，预算30万左右，需要高载重。"
}
```

返回：
```json
{
  "scene": "...",
  "content": "...",
  "reply": "...",
  "solution": "..."
}
```

### POST /wecom
请求体：
```json
{
  "user": "u1001",
  "content": "你好，吊运无人机最大能带多少公斤？"
}
```

## 说明
- 如果未配置 OpenAI Key，系统会自动使用本地规则型降级回复，保证 Demo 可跑。
- `data/knowledge.txt` 可继续补充行业资料、产品参数、话术模板、FAQ。
- 你可以把它扩展成接入飞书、企微、CRM、工单系统的生产级项目。
