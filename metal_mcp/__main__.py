#!/usr/bin/env python3
"""Master of Metal MCP Server主入口"""

import asyncio
import logging
from .server import main

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())