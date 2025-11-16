"""
配置文件 - 统一管理所有配置项
"""
import os

# 服务器配置
SERVER_HOST = "0.0.0.0"
SERVER_PORT = 5000
DEBUG_MODE = True

# 系统配置（无需AI模型）

# Word模板配置
TEMPLATE_PATH = "template.docx"  # 可选的Word模板路径
USE_TEMPLATE = os.path.exists(TEMPLATE_PATH)  # 自动检测是否使用模板

# 文件配置
OUTPUT_FILENAME_PREFIX = "会议记录"  # 输出文件名前缀
DATETIME_FORMAT = "%Y%m%d_%H%M%S"  # 文件名时间戳格式

# 输入验证配置
MIN_INPUT_LENGTH = 10  # 最小输入字符数
MAX_INPUT_LENGTH = 5000  # 最大输入字符数

# 日志配置
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'

# CORS配置
CORS_ORIGINS = "*"  # 允许的跨域来源，生产环境应该设置具体域名

# 已删除AI提示词模板
