"""
会议记录生成系统 - 启动脚本
统一的服务启动入口
"""
import sys
import os

# 添加.venv到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '.venv'))

from app import app, logger

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🚀 会议记录生成系统")
    print("="*60)
    print("\n📋 使用说明：")
    print("  1. 在浏览器中打开: 页面.html")
    print("  2. 输入会议信息")
    print("  3. 点击生成按钮")
    print("  4. 文档立即生成并下载")
    print("\n" + "="*60)
    print("🌐 服务地址: http://localhost:5000")
    print("📝 API接口: http://localhost:5000/generate-meeting-doc")
    print("💚 健康检查: http://localhost:5000/health")
    print("⚡ 模式: 规则提取（极速生成）")
    print("="*60 + "\n")
    
    try:
        app.run(host="0.0.0.0", port=5000, debug=True)
    except KeyboardInterrupt:
        print("\n\n👋 服务已停止")
    except Exception as e:
        logger.error(f"启动失败: {str(e)}")
        print(f"\n❌ 启动失败: {str(e)}")
        sys.exit(1)
