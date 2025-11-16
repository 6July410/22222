import sys
import json
import io
import logging
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs
from datetime import datetime
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

# -------------------------- 配置参数（可自定义） --------------------------
TEMPLATE_PATH = "meeting_template.docx"  # 模板文件名
DEFAULT_MODEL = "llama3"  # 默认使用的Ollama模型
SERVER_PORT = 8000  # 服务端口
LOG_FILE = "meeting2doc.log"  # 日志文件
# --------------------------------------------------------------------------

# 配置日志（记录错误和操作）
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.FileHandler(LOG_FILE), logging.StreamHandler()]
)


class MeetingDocGenerator:
    """会议文档生成核心类"""

    @staticmethod
    def check_dependencies():
        """检查必要依赖是否安装"""
        try:
            import ollama
        except ImportError:
            raise ImportError("未检测到ollama库，请执行 'pip install ollama' 安装")

    @staticmethod
    def create_default_template():
        """当模板文件不存在时，自动创建默认模板"""
        try:
            doc = Document()
            # 设置标题
            title = doc.add_heading("会议记录", 0)
            title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

            # 添加基础信息段落
            doc.add_paragraph("会议主题：{topic}")
            doc.add_paragraph("会议时间：{time}")
            doc.add_paragraph("会议地点：{location}")
            doc.add_paragraph("参会人员：{participants}")
            doc.add_paragraph("会议时长：{duration}")
            doc.add_paragraph("\n全局准备事项：{global_prepare}")

            # 保存默认模板
            doc.save(TEMPLATE_PATH)
            logging.info(f"已自动创建默认模板：{TEMPLATE_PATH}")
        except Exception as e:
            logging.error(f"创建默认模板失败：{str(e)}")
            raise

    @staticmethod
    def extract_meeting_info(input_text, model=DEFAULT_MODEL):
        """调用Ollama提取会议信息（增强错误处理）"""
        try:
            import ollama
        except ImportError:
            raise ImportError("ollama库未安装，请先安装")

        prompt = f"""
        请从以下文字中提取会议关键信息，严格按照JSON格式返回，字段说明：
        - topic: 会议主题（必填）
        - time: 会议时间（精确到日期和时间，必填）
        - location: 会议地点（必填）
        - participants: 参会人员（逗号分隔，必填）
        - duration: 会议时长（如：2小时，必填）
        - topics_list: 议题列表（数组，每个元素含name/leader/prepare）
        - global_prepare: 全局准备事项（逗号分隔，可选）

        输入文字：{input_text}

        输出要求：仅返回JSON字符串，不要任何额外文字！
        """

        try:
            # 检查模型是否存在
            models = ollama.list()
            if not any(m["name"].startswith(model) for m in models["models"]):
                raise ValueError(f"模型 {model} 未找到，请先执行 'ollama pull {model}' 下载")

            # 调用模型
            response = ollama.chat(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                stream=False
            )
            content = response["message"]["content"].strip()
            return json.loads(content)  # 解析JSON

        except ollama.NotRunningError:
            raise RuntimeError("Ollama服务未启动，请先打开Ollama并启动服务（执行'ollama run 模型名'）")
        except json.JSONDecodeError:
            logging.error(f"模型返回非JSON格式：{content}")
            raise ValueError("大模型返回格式错误，请检查输入内容是否清晰")
        except Exception as e:
            logging.error(f"提取会议信息失败：{str(e)}")
            raise

    @staticmethod
    def fill_word_template(meeting_info):
        """填充Word模板（优化格式和兼容性）"""
        try:
            # 加载模板
            doc = Document(TEMPLATE_PATH)

            # 替换基础信息占位符
            for para in doc.paragraphs:
                for key, value in meeting_info.items():
                    if isinstance(value, list):
                        continue  # 列表类型单独处理
                    placeholder = f"{{{key}}}"
                    if placeholder in para.text:
                        para.text = para.text.replace(placeholder, str(value) if value else "未提及")
                        # 设置段落格式
                        para.style.font.name = "微软雅黑"
                        para.style.font.size = Pt(10.5)

            # 处理议题列表（添加到文档末尾）
            topics = meeting_info.get("topics_list", [])
            if topics:
                doc.add_heading("\n会议议题详情", level=1)
                for i, topic in enumerate(topics, 1):
                    # 议题标题
                    topic_para = doc.add_paragraph(f"议题{i}：{topic.get('name', '未命名')}")
                    topic_para.style.font.bold = True
                    # 议题详情
                    doc.add_paragraph(f"负责人：{topic.get('leader', '未指定')}")
                    doc.add_paragraph(f"准备事项：{topic.get('prepare', '无')}")
                    doc.add_paragraph("")  # 空行分隔

            # 保存到内存流
            buffer = io.BytesIO()
            doc.save(buffer)
            buffer.seek(0)
            return buffer

        except Exception as e:
            logging.error(f"填充Word模板失败：{str(e)}")
            raise


class RequestHandler(BaseHTTPRequestHandler):
    """HTTP请求处理器（优化前端交互）"""

    def _set_headers(self, status=200, content_type="text/html"):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()

    def do_GET(self):
        """返回前端页面（增加加载状态和提示）"""
        html = """
        <!DOCTYPE html>
        <html lang="zh-CN">
        <head>
            <meta charset="UTF-8">
            <title>会议记录生成器</title>
            <style>
                body { max-width: 900px; margin: 2rem auto; padding: 0 1rem; font-family: '微软雅黑', sans-serif; }
                .container { box-shadow: 0 0 10px #eee; padding: 2rem; border-radius: 8px; }
                textarea { width: 100%; height: 200px; padding: 1rem; margin: 1rem 0; 
                          border: 1px solid #ccc; border-radius: 4px; font-size: 14px; }
                button { padding: 0.8rem 2rem; background: #4285f4; color: white; border: none; 
                        border-radius: 4px; cursor: pointer; font-size: 14px; }
                button:hover { background: #3367d6; }
                button:disabled { background: #ccc; cursor: not-allowed; }
                .status { margin-top: 1rem; padding: 1rem; border-radius: 4px; font-size: 14px; }
                .success { background: #e6f4ea; color: #137333; }
                .error { background: #fce8e6; color: #c5221f; }
                .loading { background: #f0f7ff; color: #1967d2; }
                .tips { color: #666; font-size: 13px; margin: 0.5rem 0; }
            </style>
        </head>
        <body>
            <div class="container">
                <h2>会议记录自动生成工具</h2>
                <p class="tips">提示：请输入会议相关信息（如时间、地点、参会人、议题等），系统将自动提取并生成Word文档</p>
                <textarea id="inputText" placeholder="示例：下周三下午3点，在公司三楼大会议室召开产品评审会，参会人有张三（产品）、李四（技术），主要讨论新功能上线时间，需要提前准备原型图和技术方案..."></textarea>
                <br>
                <button id="generateBtn" onclick="generateDoc()">生成Word文档</button>
                <div id="status" class="status"></div>
            </div>

            <script>
                async function generateDoc() {
                    const input = document.getElementById("inputText").value.trim();
                    const btn = document.getElementById("generateBtn");
                    const statusEl = document.getElementById("status");

                    // 输入验证
                    if (!input) {
                        statusEl.textContent = "请输入会议信息后再生成！";
                        statusEl.className = "status error";
                        return;
                    }

                    // 状态更新
                    btn.disabled = true;
                    statusEl.textContent = "正在提取信息并生成文档...（请稍候）";
                    statusEl.className = "status loading";

                    try {
                        // 调用后端接口
                        const response = await fetch("/generate", {
                            method: "POST",
                            headers: { "Content-Type": "application/x-www-form-urlencoded" },
                            body: `text=${encodeURIComponent(input)}`
                        });

                        if (!response.ok) {
                            const errorMsg = await response.text();
                            throw new Error(errorMsg || "生成失败，请重试");
                        }

                        // 下载文件
                        const blob = await response.blob();
                        const url = URL.createObjectURL(blob);
                        const a = document.createElement("a");
                        a.href = url;
                        a.download = `会议记录_${new Date().toLocaleString().replace(/[/: ]/g, '-')}.docx`;
                        a.click();
                        URL.revokeObjectURL(url);

                        // 成功提示
                        statusEl.textContent = "文档生成成功！已自动下载～";
                        statusEl.className = "status success";
                    } catch (e) {
                        statusEl.textContent = "错误：" + e.message;
                        statusEl.className = "status error";
                        console.error(e);
                    } finally {
                        btn.disabled = false;
                    }
                }
            </script>
        </body>
        </html>
        """
        self._set_headers()
        self.wfile.write(html.encode("utf-8"))

    def do_POST(self):
        """处理文档生成请求"""
        if self.path == "/generate":
            try:
                # 读取请求数据
                content_length = int(self.headers["Content-Length"])
                post_data = parse_qs(self.rfile.read(content_length).decode("utf-8"))
                input_text = post_data.get("text", [""])[0].strip()

                if not input_text:
                    self._set_headers(status=400)
                    self.wfile.write("输入内容不能为空".encode("utf-8"))
                    return

                # 核心流程：检查依赖 → 提取信息 → 填充模板
                MeetingDocGenerator.check_dependencies()
                meeting_info = MeetingDocGenerator.extract_meeting_info(input_text)
                doc_buffer = MeetingDocGenerator.fill_word_template(meeting_info)

                # 返回生成的文件
                self._set_headers(
                    content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )
                self.wfile.write(doc_buffer.getvalue())
                logging.info("文档生成成功")

            except Exception as e:
                self._set_headers(status=500)
                error_msg = str(e)
                self.wfile.write(error_msg.encode("utf-8"))
                logging.error(f"处理请求失败：{error_msg}")
        else:
            self._set_headers(status=404)
            self.wfile.write("路径不存在".encode("utf-8"))


def main():
    """主函数（优化启动流程）"""
    try:
        # 检查并创建模板
        import os
        if not os.path.exists(TEMPLATE_PATH):
            MeetingDocGenerator.create_default_template()

        # 启动服务
        server_address = ("localhost", SERVER_PORT)
        httpd = HTTPServer(server_address, RequestHandler)
        logging.info(f"服务已启动，浏览器访问：http://localhost:{SERVER_PORT}")
        logging.info("使用完成后按 Ctrl+C 关闭服务")
        httpd.serve_forever()

    except KeyboardInterrupt:
        logging.info("用户终止服务，程序退出")
        sys.exit(0)
    except Exception as e:
        logging.critical(f"启动失败：{str(e)}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()