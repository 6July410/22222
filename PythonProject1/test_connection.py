"""
测试前后端连接
验证服务是否正常运行
"""
import requests
import json
import sys

BASE_URL = "http://127.0.0.1:5000"

def test_health():
    """测试健康检查接口"""
    print("🔍 测试健康检查接口...")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ 健康检查通过")
            print(f"   状态: {data.get('status')}")
            print(f"   Ollama: {data.get('ollama')}")
            print(f"   模型: {data.get('model')}")
            return True
        else:
            print(f"❌ 健康检查失败: HTTP {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ 无法连接到服务器")
        print("   请确保后端服务已启动: python start_server.py")
        return False
    except Exception as e:
        print(f"❌ 健康检查异常: {str(e)}")
        return False

def test_generate_doc():
    """测试文档生成接口"""
    print("\n🔍 测试文档生成接口...")
    
    test_input = """
    明天上午10点在会议室A召开项目启动会，主持人是项目经理张伟，
    参会人员包括开发团队的李明、王芳，设计团队的刘洋，以及产品经理陈晨。
    会议主要讨论项目需求、时间规划和资源分配，预计持续1.5小时。
    """
    
    try:
        print("   发送测试请求...")
        response = requests.post(
            f"{BASE_URL}/generate-meeting-doc",
            json={"input_text": test_input},
            timeout=60
        )
        
        if response.status_code == 200:
            print("✅ 文档生成成功")
            print(f"   文件大小: {len(response.content)} 字节")
            print(f"   内容类型: {response.headers.get('Content-Type')}")
            
            # 保存测试文件
            with open("test_meeting.docx", "wb") as f:
                f.write(response.content)
            print("   测试文件已保存: test_meeting.docx")
            return True
        else:
            print(f"❌ 文档生成失败: HTTP {response.status_code}")
            try:
                error_data = response.json()
                print(f"   错误信息: {error_data.get('error')}")
                print(f"   详细信息: {error_data.get('message')}")
            except:
                print(f"   响应内容: {response.text[:200]}")
            return False
            
    except requests.exceptions.Timeout:
        print("❌ 请求超时")
        print("   Ollama可能响应较慢，请检查Ollama服务状态")
        return False
    except Exception as e:
        print(f"❌ 测试异常: {str(e)}")
        return False

def test_error_handling():
    """测试错误处理"""
    print("\n🔍 测试错误处理...")
    
    # 测试空输入
    print("   测试空输入...")
    try:
        response = requests.post(
            f"{BASE_URL}/generate-meeting-doc",
            json={"input_text": ""},
            timeout=5
        )
        if response.status_code == 400:
            print("   ✅ 空输入验证正常")
        else:
            print(f"   ⚠️ 空输入返回: HTTP {response.status_code}")
    except Exception as e:
        print(f"   ❌ 测试失败: {str(e)}")
    
    # 测试过短输入
    print("   测试过短输入...")
    try:
        response = requests.post(
            f"{BASE_URL}/generate-meeting-doc",
            json={"input_text": "测试"},
            timeout=5
        )
        if response.status_code == 400:
            print("   ✅ 过短输入验证正常")
        else:
            print(f"   ⚠️ 过短输入返回: HTTP {response.status_code}")
    except Exception as e:
        print(f"   ❌ 测试失败: {str(e)}")
    
    return True

def main():
    print("="*60)
    print("🧪 会议记录生成系统 - 连接测试")
    print("="*60)
    
    # 测试健康检查
    if not test_health():
        print("\n❌ 服务未启动或无法访问")
        print("\n请先启动后端服务:")
        print("  python start_server.py")
        sys.exit(1)
    
    # 测试文档生成
    test_generate_doc()
    
    # 测试错误处理
    test_error_handling()
    
    print("\n" + "="*60)
    print("✅ 测试完成")
    print("="*60)
    print("\n💡 提示:")
    print("  - 在浏览器中打开 页面.html 开始使用")
    print("  - 或访问 http://localhost:5000/health 查看服务状态")

if __name__ == "__main__":
    main()
