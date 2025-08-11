"""Master of Metal MCP Server核心实现"""

import asyncio
import json
import logging
from typing import Any, Dict, List, Optional
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from .metal_api import MetalAPI

logger = logging.getLogger(__name__)

# 初始化金属音乐API
metal_api = MetalAPI()

# 创建MCP服务器实例
server = Server("master-of-metal")

@server.list_tools()
async def list_tools() -> List[Tool]:
    """列出所有可用的金属音乐工具"""
    return [
        Tool(
            name="search_band",
            description="搜索金属乐队信息，包括成员、历史、风格等",
            inputSchema={
                "type": "object",
                "properties": {
                    "band_name": {
                        "type": "string",
                        "description": "乐队名称"
                    },
                    "include_members": {
                        "type": "boolean",
                        "description": "是否包含成员信息",
                        "default": True
                    }
                },
                "required": ["band_name"]
            }
        ),
        Tool(
            name="get_album_info",
            description="获取专辑详细信息，包括曲目列表、发行信息等",
            inputSchema={
                "type": "object",
                "properties": {
                    "album_name": {
                        "type": "string",
                        "description": "专辑名称"
                    },
                    "band_name": {
                        "type": "string",
                        "description": "乐队名称（可选，提高搜索准确性）"
                    }
                },
                "required": ["album_name"]
            }
        ),
        Tool(
            name="get_lyrics",
            description="搜索歌词内容",
            inputSchema={
                "type": "object",
                "properties": {
                    "song_title": {
                        "type": "string",
                        "description": "歌曲标题"
                    },
                    "band_name": {
                        "type": "string",
                        "description": "乐队名称"
                    }
                },
                "required": ["song_title", "band_name"]
            }
        ),
        Tool(
            name="get_subgenres",
            description="获取金属音乐子流派信息和特点",
            inputSchema={
                "type": "object",
                "properties": {
                    "genre": {
                        "type": "string",
                        "description": "子流派名称（如death metal, black metal等）"
                    }
                },
                "required": ["genre"]
            }
        ),
        Tool(
            name="recommend_similar",
            description="根据给定乐队推荐相似的金属乐队",
            inputSchema={
                "type": "object",
                "properties": {
                    "band_name": {
                        "type": "string",
                        "description": "参考乐队名称"
                    },
                    "limit": {
                        "type": "integer",
                        "description": "推荐数量限制",
                        "default": 5
                    }
                },
                "required": ["band_name"]
            }
        ),
        Tool(
            name="search_china_platforms",
            description="搜索国内音乐平台（网易云、QQ音乐、豆瓣）",
            inputSchema={
                "type": "object",
                "properties": {
                    "keyword": {
                        "type": "string",
                        "description": "搜索关键词（乐队名或歌曲名）"
                    },
                    "platform": {
                        "type": "string",
                        "description": "指定平台：all, netease, qq, douban",
                        "default": "all"
                    }
                },
                "required": ["keyword"]
            }
        ),
        Tool(
            name="search_china_concerts",
            description="搜索国内演出信息（秀动、大麦等平台）",
            inputSchema={
                "type": "object",
                "properties": {
                    "artist": {
                        "type": "string",
                        "description": "艺人名称"
                    },
                    "city": {
                        "type": "string",
                        "description": "城市名称（可选）"
                    }
                },
                "required": ["artist"]
            }
        )
    ]

@server.call_tool()
async def call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
    """处理工具调用"""
    try:
        if name == "search_band":
            result = await metal_api.search_band(
                arguments["band_name"],
                arguments.get("include_members", True)
            )
        elif name == "get_album_info":
            result = await metal_api.get_album_info(
                arguments["album_name"],
                arguments.get("band_name")
            )
        elif name == "get_lyrics":
            result = await metal_api.get_lyrics(
                arguments["song_title"],
                arguments["band_name"]
            )
        elif name == "get_subgenres":
            result = await metal_api.get_subgenre_info(
                arguments["genre"]
            )
        elif name == "recommend_similar":
            result = await metal_api.recommend_similar(
                arguments["band_name"],
                arguments.get("limit", 5)
            )
        elif name == "search_china_platforms":
            result = await metal_api.search_china_platforms(
                arguments["keyword"],
                arguments.get("platform", "all")
            )
        elif name == "search_china_concerts":
            result = await metal_api.search_china_concerts(
                arguments["artist"],
                arguments.get("city")
            )
        else:
            raise ValueError(f"未知工具: {name}")
        
        return [TextContent(
            type="text",
            text=json.dumps(result, ensure_ascii=False, indent=2)
        )]
    
    except Exception as e:
        logger.error(f"工具调用错误 {name}: {e}")
        return [TextContent(
            type="text",
            text=f"错误: {str(e)}"
        )]

async def main():
    """启动MCP服务器"""
    logger.info("启动Master of Metal MCP服务器...")
    async with stdio_server() as streams:
        await server.run(
            streams[0], streams[1],
            server.create_initialization_options()
        )