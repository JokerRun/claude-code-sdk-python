#!/usr/bin/env python3
"""简单的语法和结构验证"""

import ast
import os

def validate_syntax(file_path):
    """验证Python文件的语法"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 解析AST
        tree = ast.parse(content)
        print(f"✅ {file_path} 语法正确")
        return True
    except SyntaxError as e:
        print(f"❌ {file_path} 语法错误: {e}")
        return False
    except Exception as e:
        print(f"❌ {file_path} 验证失败: {e}")
        return False

def check_return_raw_json_option(file_path):
    """检查是否添加了return_raw_json选项"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if 'return_raw_json' in content:
            print(f"✅ {file_path} 包含 return_raw_json 选项")
            return True
        else:
            print(f"❌ {file_path} 缺少 return_raw_json 选项")
            return False
    except Exception as e:
        print(f"❌ 检查 {file_path} 失败: {e}")
        return False

def check_query_function(file_path):
    """检查query函数的修改"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 检查Union类型
        if 'Union[Message, dict[str, Any]]' in content:
            print(f"✅ {file_path} 包含正确的返回类型注解")
        else:
            print(f"❌ {file_path} 缺少正确的返回类型注解")
            return False
            
        # 检查条件逻辑
        if 'if options.return_raw_json:' in content:
            print(f"✅ {file_path} 包含条件逻辑")
        else:
            print(f"❌ {file_path} 缺少条件逻辑")
            return False
            
        return True
    except Exception as e:
        print(f"❌ 检查 {file_path} 失败: {e}")
        return False

def check_client_methods(file_path):
    """检查client.py中的方法"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 检查新方法
        if 'process_query_raw' in content:
            print(f"✅ {file_path} 包含 process_query_raw 方法")
        else:
            print(f"❌ {file_path} 缺少 process_query_raw 方法")
            return False
            
        return True
    except Exception as e:
        print(f"❌ 检查 {file_path} 失败: {e}")
        return False

def main():
    """主函数"""
    print("开始验证代码实现...")
    
    files_to_check = [
        'src/claude_code_sdk/types.py',
        'src/claude_code_sdk/query.py',
        'src/claude_code_sdk/_internal/client.py'
    ]
    
    all_valid = True
    
    # 验证语法
    for file_path in files_to_check:
        if not validate_syntax(file_path):
            all_valid = False
    
    # 检查具体实现
    if not check_return_raw_json_option('src/claude_code_sdk/types.py'):
        all_valid = False
    
    if not check_query_function('src/claude_code_sdk/query.py'):
        all_valid = False
    
    if not check_client_methods('src/claude_code_sdk/_internal/client.py'):
        all_valid = False
    
    if all_valid:
        print("\n🎉 代码实现验证通过！")
        print("\n实现摘要:")
        print("1. ✅ 在 ClaudeCodeOptions 中添加了 return_raw_json: bool = False")
        print("2. ✅ 修改了 query() 函数返回类型为 Union[Message, dict[str, Any]]")
        print("3. ✅ 添加了条件逻辑来决定返回原始JSON还是解析后的消息")
        print("4. ✅ 在 InternalClient 中添加了 process_query_raw() 方法")
        print("\n使用方法:")
        print("```python")
        print("from claude_code_sdk import query, ClaudeCodeOptions")
        print("")
        print("# 返回原始JSON")
        print("options = ClaudeCodeOptions(return_raw_json=True)")
        print("async for message in query(prompt='你好', options=options):")
        print("    print(message)  # dict[str, Any]")
        print("")
        print("# 返回解析后的消息（默认）")
        print("options = ClaudeCodeOptions(return_raw_json=False)")
        print("async for message in query(prompt='你好', options=options):")
        print("    print(message)  # Message")
        print("```")
    else:
        print("\n❌ 代码实现验证失败")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())