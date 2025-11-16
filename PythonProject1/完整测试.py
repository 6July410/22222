"""
完整功能测试 - 验证前后端连接和文档生成
"""
import requests
import sys
import time

BASE_URL = "http://127.0.0.1:5000"

# 图片中的示例输入
EXAMPLE_INPUT = """
下周三下午三点，我想在公司三楼的大会议室开个会，参会的有市场部的李明、张娜，技术部的王磊，还有新来的实习生赵晓雨。会议主要讨三件事，一是讨论下季度的产品推广方案，特别是线上广告投放的预算分配，李明你准备下相关数据；二是同步下新版 APP 的研发进度，王磊负责这块；三是安排下月底的团建活动，张娜你牵头，大家看有想去近郊的民宿还是去爬山，赵晓雨可以多听听大家的意见。对了，会议大概开两个小时，记得提前把会议资料发到群里。
"""

def print_section(title):
    """打印分节标题"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def test_health():
    """测试1：健康检查"""
    print_section("测试1：健康检查")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ 服务运行正常")
            print(f"   Ollama状态: {data.get('ollama')}")
            print(f"   默认模型: {data.get('default_model')}")
            return True
        else:
            print(f"❌ 健康检查失败: HTTP {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 无法连接到服务器: {str(e)}")
        print("   请确保运行: python start_server.py")
        return False

def test_models():
    """测试2：获取模型列表"""
    print_section("测试2：获取模型列表")
    try:
        response = requests.get(f"{BASE_URL}/models", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ 模型列表获取成功")
            print(f"   默认模型: {data.get('default_model')}")
            print("   支持的模型:")
            for model in data.get('supported_models', []):
                status = "✓ 已安装" if model.get('installed') else "✗ 未安装"
                print(f"     - {model['display']}: {status}")
            return True
        else:
            print(f"⚠️ 获取模型列表失败: HTTP {response.status_code}")
            return False
    except Exception as e:
        print(f"⚠️ 获取模型列表异常: {str(e)}")
        return False

def test_generate_doc():
    """测试3：生成会议记录文档"""
    print_section("测试3：生成会议记录文档")
    
    print("📝 使用示例输入:")
    print(EXAMPLE_INPUT.strip())
    print("\n⏳ 正在生成文档（这可能需要30-60秒）...")
    
    start_time = time.time()
    
    try:
        response = requests.post(
            f"{BASE_URL}/generate-meeting-doc",
            json={"input_text": EXAMPLE_INPUT.strip()},
            timeout=90
        )
        
        elapsed_time = time.time() - start_time
        
        if response.status_code == 200:
            print(f"✅ 文档生成成功！（耗时: {elapsed_time:.1f}秒）")
            print(f"   文件大小: {len(response.content)} 字节")
            
            # 保存文件
            filename = "完整测试_会议记录.docx"
            with open(filename, "wb") as f:
                f.write(response.content)
            print(f"   文件已保存: {filename}")
            print("\n📋 预期输出格式:")
            print("   ✓ 会议主题: 下季度产品推广方案")
            print("   ✓ 会议地点: 公司三楼大会议室")
            print("   ✓ 参会人员: 李明、张娜、王磊、赵晓雨")
            print("   ✓ 会议时常: 约两小时")
            print("   ✓ 议题1: 下季度产品推广方案（线上广告投放预算分配）")
            print("   ✓ 议题2: 新版 APP 研发进度")
            print("   ✓ 议题3: 下月底团建活动安排")
            print("\n💡 请打开生成的Word文档查看详细内容")
            return True
        else:
            print(f"❌ 文档生成失败: HTTP {response.status_code}")
            try:
                error_data = response.json()
                print(f"   错误: {error_data.get('error')}")
                print(f"   详情: {error_data.get('message')}")
            except:
                print(f"   响应: {response.text[:200]}")
            return False
            
    except requests.exceptions.Timeout:
        print("❌ 请求超时")
        print("   可能原因:")
        print("   1. Ollama服务未启动")
        print("   2. 模型未安装")
        print("   3. 模型响应较慢")
        return False
    except Exception as e:
        print(f"❌ 生成异常: {str(e)}")
        return False

def main():
    print("\n" + "🧪 会议记录生成系统 - 完整功能测试".center(60, "="))
    
    # 测试1：健康检查
    if not test_health():
        print("\n❌ 服务未启动，测试终止")
        print("\n请先启动服务:")
        print("  python start_server.py")
        sys.exit(1)
    
    # 测试2：模型列表
    test_models()
    
    # 测试3：生成文档
    success = test_generate_doc()
    
    # 总结
    print_section("测试总结")
    if success:
        print("✅ 所有测试通过！")
        print("\n📖 使用说明:")
        print("  1. 在浏览器中打开: 页面.html")
        print("  2. 选择AI模型（推荐使用已安装的模型）")
        print("  3. 输入会议信息或点击'加载示例'")
        print("  4. 点击'生成会议记录文档'")
        print("  5. 文档将自动下载")
    else:
        print("❌ 部分测试失败")
        print("\n故障排查:")
        print("  1. 确认Ollama服务已启动: ollama serve")
        print("  2. 确认模型已安装: ollama pull llama3")
        print("  3. 查看后端日志获取详细错误信息")
    
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
