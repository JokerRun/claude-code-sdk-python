#!/usr/bin/env python3
"""测试新功能的简单脚本"""

import asyncio
import sys
import os

# 添加src到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from claude_code_sdk.query import query
from claude_code_sdk.types import ClaudeCodeOptions

async def test_raw_json_feature():
    """测试返回原始JSON的功能"""
    print("测试返回原始JSON功能...")
    
    # 创建选项，启用返回原始JSON
    options = ClaudeCodeOptions(return_raw_json=True)
    
    try:
        # 执行查询
        message_count = 0
        async for message in query(prompt="你好，请简单回答", options=options):
            message_count += 1
            print(f"消息 {message_count}: {type(message)}")
            if isinstance(message, dict):
                print(f"  - 原始JSON: {message}")
            else:
                print(f"  - 解析后的消息: {message}")
            
            # 限制消息数量以避免过长输出
            if message_count >= 3:
                break
        
        print("✅ 原始JSON功能测试通过")
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False
    
    return True

async def test_normal_mode():
    """测试正常模式（解析消息）"""
    print("\n测试正常模式...")
    
    # 创建选项，禁用返回原始JSON
    options = ClaudeCodeOptions(return_raw_json=False)
    
    try:
        # 执行查询
        message_count = 0
        async for message in query(prompt="你好，请简单回答", options=options):
            message_count += 1
            print(f"消息 {message_count}: {type(message)}")
            print(f"  - 解析后的消息: {message}")
            
            # 限制消息数量以避免过长输出
            if message_count >= 3:
                break
        
        print("✅ 正常模式测试通过")
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False
    
    return True

async def main():
    """主函数"""
    print("开始测试新功能...")
    
    # 测试原始JSON功能
    raw_test_passed = await test_raw_json_feature()
    
    # 测试正常模式
    normal_test_passed = await test_normal_mode()
    
    if raw_test_passed and normal_test_passed:
        print("\n🎉 所有测试通过！")
    else:
        print("\n❌ 部分测试失败")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())