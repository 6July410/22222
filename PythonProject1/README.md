# 会议记录生成系统

基于AI的会议记录自动生成工具，通过自然语言输入自动提取会议信息并生成格式化的Word文档。

## 功能特点

- 🤖 AI智能提取会议关键信息
- 📝 自动生成格式化Word文档
- 🎨 现代化Web界面
- ⚡ 实时反馈和错误提示
- 📱 响应式设计，支持移动端

## 技术栈

### 后端
- Flask - Web框架
- Ollama - 本地大语言模型
- python-docx - Word文档生成

### 前端
- 原生HTML/CSS/JavaScript
- Axios - HTTP请求

## 快速开始

### Windows用户（推荐）

双击运行 `启动服务.bat`，脚本会自动检查环境并启动服务。

### 手动安装步骤

#### 1. 安装Ollama

访问 [Ollama官网](https://ollama.ai/) 下载并安装Ollama。

安装完成后，拉取llama3模型：
```bash
ollama pull llama3
```

启动Ollama服务（如果未自动启动）：
```bash
ollama serve
```

#### 2. 安装Python依赖

```bash
pip install -r requirements.txt
```

#### 3. 启动后端服务

```bash
python start_server.py
```

服务将在 `http://127.0.0.1:5000` 启动。

#### 4. 打开前端页面

直接在浏览器中打开 `页面.html` 文件。

#### 5. 测试连接（可选）

```bash
python test_connection.py
```

## 使用方法

1. 在文本框中输入会议相关信息，例如：
   ```
   明天上午10点在会议室A召开项目启动会，主持人是项目经理张伟，
   参会人员包括开发团队的李明、王芳，设计团队的刘洋，以及产品经理陈晨。
   会议主要讨论项目需求、时间规划和资源分配，预计持续1.5小时。
   ```

2. 点击"生成会议记录文档"按钮

3. 系统会自动提取信息并生成Word文档下载

## API接口

### 健康检查
```
GET /health
```

### 生成会议文档
```
POST /generate-meeting-doc
Content-Type: application/json

{
  "input_text": "会议相关文字..."
}
```

## 项目结构

```
.
├── 页面.html              # 前端界面
├── start_server.py        # 服务启动脚本
├── config.py              # 配置文件
├── test_connection.py     # 连接测试脚本
├── 启动服务.bat           # Windows快速启动脚本
├── requirements.txt       # Python依赖
├── README.md              # 项目文档
├── .venv/
│   ├── app.py            # Flask后端主程序
│   └── meeting2doc.py    # 备用实现
└── template.docx          # Word模板（可选）
```

## 配置说明

在 `config.py` 中可以修改以下配置：

### Ollama配置
- `OLLAMA_MODEL`: 模型名称（默认：llama3）
- `OLLAMA_TIMEOUT`: 请求超时时间（默认：60秒）
- `OLLAMA_TEMPERATURE`: 生成温度（默认：0.3）
- `OLLAMA_MAX_TOKENS`: 最大生成token数（默认：1000）

### 服务器配置
- `SERVER_HOST`: 服务器地址（默认：0.0.0.0）
- `SERVER_PORT`: 服务器端口（默认：5000）
- `DEBUG_MODE`: 调试模式（默认：True）

### 文件配置
- `TEMPLATE_PATH`: Word模板路径（默认：template.docx）
- `OUTPUT_FILENAME_PREFIX`: 输出文件名前缀（默认：会议记录）
- `MIN_INPUT_LENGTH`: 最小输入长度（默认：10字）
- `MAX_INPUT_LENGTH`: 最大输入长度（默认：5000字）

## 自定义模板

如果需要使用自定义Word模板，创建 `template.docx` 文件并使用以下占位符：

- `{meeting_topic}` - 会议主题
- `{meeting_time}` - 会议时间
- `{meeting_location}` - 会议地点
- `{meeting_participants}` - 参会人员
- `{meeting_duration}` - 会议时长
- `{global_prepare}` - 会前准备

## 快捷键

- `Ctrl + Enter` - 快速生成文档
- `Esc` - 关闭提示信息

## 故障排除

### Ollama连接失败
确保Ollama服务已启动：
```bash
ollama serve
```

### 模型未找到
拉取所需模型：
```bash
ollama pull llama3
```

### 跨域问题
确保后端已启用CORS（代码中已配置）

## 许可证

MIT License
