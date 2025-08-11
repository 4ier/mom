#!/usr/bin/env python3
"""Master of Metal MCP服务器启动脚本"""

import sys
import os
import asyncio
import logging

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from metal_mcp.server import main

if __name__ == "__main__":
    # 设置日志
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # 启动服务器
    asyncio.run(main())