"""
测试表格格式的会议记录生成
"""
import requests
import sys

BASE_URL = "http://127.0.0.1:5000"

def test_generate_table_format():
    """测试生成表格格式的会议记录"""
    print("="*60)
    print("🧪 测试表格格式会议记录生成")
    print("="*60)
    
    test_input = """
    明天上午10点在会议室A召开项目启动会，主持人是项目经理张伟，
    参会人员包括开发团队的李明、王芳，设计团队的刘洋，以及产品经理陈晨。
    会议主要讨论以下议题：
    1. 项目需求评审，负责人是产品经理陈晨，需要提前准备需求文档
    2. 技术方案讨论，负责人是技术总监李明，需要准备技术架构图
    3. 时间规划确认，负责人是项目经理张伟
    会议预计持续1.5小时。
    """
    
    print("\n📝 测试输入：")
    print(test_input.strip())
    print("\n" + "="*60)
    
    try:
        print("\n⏳ 正在生成文档...")
        response = requests.post(
            f"{BASE_URL}/generate-meeting-doc",
            json={"input_text": test_input},
            timeout=60
        )
        
        if response.status_code == 200:
            print("✅ 文档生成成功！")
            print(f"   文件大小: {len(response.content)} 字节")
            
            # 保存测试文件
            filename = "test_table_format.docx"
            with open(filename, "wb") as f:
                f.write(response.content)
            print(f"   测试文件已保存: {filename}")
            print("\n💡 请打开文件查看表格格式是否符合要求")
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
            
    except requests.exceptions.ConnectionError:
        print("❌ 无法连接到服务器")
        print("   请确保后端服务已启动: python start_server.py")
        return False
    except requests.exceptions.Timeout:
        print("❌ 请求超时")
        print("   Ollama可能响应较慢，请检查Ollama服务状态")
        return False
    except Exception as e:
        print(f"❌ 测试异常: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_generate_table_format()
    print("\n" + "="*60)
    if success:
        print("✅ 测试完成")
    else:
        print("❌ 测试失败")
    print("="*60)
    sys.exit(0 if success else 1)
