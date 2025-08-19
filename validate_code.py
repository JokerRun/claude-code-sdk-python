#!/usr/bin/env python3
"""简单的代码验证脚本"""

import sys
import os

# 添加src到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_import():
    """测试导入"""
    try:
        from claude_code_sdk.types import ClaudeCodeOptions
        print("✅ 成功导入 ClaudeCodeOptions")
        
        # 测试新的选项
        options = ClaudeCodeOptions(return_raw_json=True)
        print(f"✅ return_raw_json 选项: {options.return_raw_json}")
        
        options2 = ClaudeCodeOptions(return_raw_json=False)
        print(f"✅ return_raw_json 选项: {options2.return_raw_json}")
        
        # 测试默认值
        options3 = ClaudeCodeOptions()
        print(f"✅ 默认 return_raw_json: {options3.return_raw_json}")
        
        return True
    except Exception as e:
        print(f"❌ 导入失败: {e}")
        return False

def test_types():
    """测试类型定义"""
    try:
        from claude_code_sdk.types import ClaudeCodeOptions
        import inspect
        
        # 检查类定义
        sig = inspect.signature(ClaudeCodeOptions.__init__)
        params = list(sig.parameters.keys())
        
        if 'return_raw_json' in params:
            print("✅ return_raw_json 参数已添加到 ClaudeCodeOptions")
        else:
            print("❌ return_raw_json 参数未找到")
            return False
            
        return True
    except Exception as e:
        print(f"❌ 类型测试失败: {e}")
        return False

def main():
    """主函数"""
    print("开始验证代码...")
    
    # 测试导入
    import_test = test_import()
    
    # 测试类型
    types_test = test_types()
    
    if import_test and types_test:
        print("\n🎉 代码验证通过！")
        print("\n使用方法:")
        print("```python")
        print("from claude_code_sdk import query, ClaudeCodeOptions")
        print("")
        print("# 启用返回原始JSON")
        print("options = ClaudeCodeOptions(return_raw_json=True)")
        print("async for message in query(prompt='你好', options=options):")
        print("    print(message)  # 这将是原始的dict数据")
        print("")
        print("# 正常模式（默认）")
        print("options = ClaudeCodeOptions(return_raw_json=False)")
        print("async for message in query(prompt='你好', options=options):")
        print("    print(message)  # 这将是解析后的Message对象")
        print("```")
    else:
        print("\n❌ 代码验证失败")
        sys.exit(1)

if __name__ == "__main__":
    main()