"""
最终验证 - 确保前后端连接顺畅，可以生成文档
"""
import requests
import time
import os

BASE_URL = "http://127.0.0.1:5000"

def main():
    print("="*60)
    print("🔍 最终验证：前后端连接 + 文档生成")
    print("="*60)
    
    # 1. 快速健康检查
    print("\n1️⃣ 健康检查...")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=3)
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ 服务正常 | 模型: {data.get('default_model')}")
        else:
            print(f"   ❌ 服务异常: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ❌ 连接失败: {str(e)}")
        return False
    
    # 2. 快速文档生成测试
    print("\n2️⃣ 文档生成测试...")
    test_input = "明天下午2点会议室A开会，张三、李四参加，讨论项目进度，1小时。"
    
    try:
        print("   ⏳ 生成中...")
        start_time = time.time()
        
        response = requests.post(
            f"{BASE_URL}/generate-meeting-doc",
            json={"input_text": test_input, "model": "gemma3:4b"},
            timeout=90
        )
        
        elapsed = time.time() - start_time
        
        if response.status_code == 200:
            filename = f"最终验证_{int(time.time())}.docx"
            with open(filename, "wb") as f:
                f.write(response.content)
            
            file_size = len(response.content)
            print(f"   ✅ 生成成功！")
            print(f"   📄 文件: {filename}")
            print(f"   📊 大小: {file_size} 字节")
            print(f"   ⏱️ 耗时: {elapsed:.1f}秒")
            
            # 3. 验证文件
            if os.path.exists(filename) and file_size > 10000:
                print(f"   ✅ 文件验证通过")
                return True
            else:
                print(f"   ❌ 文件验证失败")
                return False
        else:
            print(f"   ❌ 生成失败: HTTP {response.status_code}")
            return False
            
    except requests.exceptions.Timeout:
        print("   ❌ 请求超时")
        return False
    except Exception as e:
        print(f"   ❌ 错误: {str(e)}")
        return False

if __name__ == "__main__":
    success = main()
    
    print("\n" + "="*60)
    if success:
        print("✅ 验证通过！系统完全就绪")
        print("\n📖 使用说明:")
        print("   1. 在浏览器中打开: 页面.html")
        print("   2. 或打开测试页面: 测试前端连接.html")
        print("   3. 选择模型: Gemma 3 4B")
        print("   4. 输入会议信息")
        print("   5. 点击生成按钮")
        print("   6. 等待文档下载")
        print("\n🎉 前后端连接正常，可以从前端页面生成文档！")
    else:
        print("❌ 验证失败")
        print("\n🔧 故障排查:")
        print("   1. 确认服务运行: python start_server.py")
        print("   2. 确认Ollama运行: ollama serve")
        print("   3. 确认模型安装: ollama list")
    print("="*60)