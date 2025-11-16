"""
测试 Gemma3:4b 模型的前后端连接
"""
import requests
import time
import sys

BASE_URL = "http://127.0.0.1:5000"

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def test_health():
    """测试健康检查"""
    print_header("步骤1：测试健康检查")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ 服务运行正常")
            print(f"   Ollama状态: {data.get('ollama')}")
            print(f"   默认模型: {data.get('default_model')}")
            
            if data.get('default_model') == 'gemma3:4b':
                print("   ✅ 已配置为 gemma3:4b")
            else:
                print(f"   ⚠️ 当前模型: {data.get('default_model')}")
            return True
        else:
            print(f"❌ 健康检查失败: HTTP {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 连接失败: {str(e)}")
        return False

def test_models():
    """测试模型列表"""
    print_header("步骤2：检查可用模型")
    try:
        response = requests.get(f"{BASE_URL}/models", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ 模型列表获取成功")
            print(f"   默认模型: {data.get('default_model')}")
            
            # 检查 gemma3:4b 是否已安装
            gemma3_installed = False
            for model in data.get('supported_models', []):
                if model['name'] == 'gemma3:4b':
                    gemma3_installed = model.get('installed', False)
                    status = "✅ 已安装" if gemma3_installed else "❌ 未安装"
                    print(f"   Gemma 3 4B: {status}")
                    break
            
            if not gemma3_installed:
                print("\n⚠️ gemma3:4b 未安装")
                print("   请运行: ollama pull gemma3:4b")
                return False
            
            return True
        else:
            print(f"⚠️ 获取模型列表失败: HTTP {response.status_code}")
            return False
    except Exception as e:
        print(f"⚠️ 错误: {str(e)}")
        return False

def test_generate_with_gemma3():
    """使用 gemma3:4b 测试文档生成"""
    print_header("步骤3：使用 Gemma3:4b 生成文档")
    
    test_input = """
    明天下午2点在会议室A开会，参会人员有张三、李四、王五。
    会议讨论两个议题：
    1. 项目进度汇报，张三负责，需要准备进度表
    2. 预算审批，李四负责
    会议预计1小时。
    """
    
    print("📝 测试输入:")
    print(test_input.strip())
    print("\n⏳ 正在使用 gemma3:4b 生成文档...")
    print("   (这可能需要30-90秒，请耐心等待)")
    
    start_time = time.time()
    
    try:
        response = requests.post(
            f"{BASE_URL}/generate-meeting-doc",
            json={
                "input_text": test_input.strip(),
                "model": "gemma3:4b"
            },
            timeout=120  # 增加超时时间
        )
        
        elapsed = time.time() - start_time
        
        if response.status_code == 200:
            print(f"\n✅ 文档生成成功！（耗时: {elapsed:.1f}秒）")
            print(f"   文件大小: {len(response.content)} 字节")
            
            # 保存文件
            filename = "gemma3_测试文档.docx"
            with open(filename, "wb") as f:
                f.write(response.content)
            print(f"   💾 已保存: {filename}")
            print("\n💡 请打开文档查看生成效果")
            return True
        else:
            print(f"\n❌ 生成失败: HTTP {response.status_code}")
            try:
                error = response.json()
                print(f"   错误: {error.get('error')}")
                print(f"   详情: {error.get('message')}")
            except:
                print(f"   响应: {response.text[:200]}")
            return False
            
    except requests.exceptions.Timeout:
        print("\n❌ 请求超时（120秒）")
        print("   可能原因:")
        print("   1. Ollama服务响应慢")
        print("   2. 模型正在加载")
        print("   3. 系统资源不足")
        return False
    except Exception as e:
        print(f"\n❌ 错误: {str(e)}")
        return False

def main():
    print("\n" + "🧪 Gemma3:4b 前后端连接测试".center(60, "="))
    
    # 步骤1：健康检查
    if not test_health():
        print("\n❌ 服务未启动，测试终止")
        print("\n请先启动服务:")
        print("  python start_server.py")
        sys.exit(1)
    
    # 步骤2：检查模型
    if not test_models():
        print("\n❌ 模型未就绪，测试终止")
        sys.exit(1)
    
    # 步骤3：生成文档
    success = test_generate_with_gemma3()
    
    # 总结
    print_header("测试总结")
    if success:
        print("✅ 所有测试通过！")
        print("\n📖 前端使用说明:")
        print("  1. 在浏览器中打开: 页面.html")
        print("  2. 模型选择: Gemma 3 4B (推荐)")
        print("  3. 输入会议信息或点击'加载示例'")
        print("  4. 点击'生成会议记录文档'")
        print("  5. 等待30-90秒，文档自动下载")
        print("\n✅ 前后端连接正常，可以从前端页面生成文档！")
    else:
        print("❌ 测试失败")
        print("\n故障排查:")
        print("  1. 确认Ollama服务运行: ollama serve")
        print("  2. 确认模型已安装: ollama list")
        print("  3. 如需安装: ollama pull gemma3:4b")
        print("  4. 查看后端日志获取详细错误")
    
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
