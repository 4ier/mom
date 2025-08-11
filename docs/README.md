# Master of Metal MCP Server

让你的AI说金属语言 - 一个专门为金属音乐设计的MCP工具

## 功能特性

### 核心功能
- 🎸 乐队信息查询（成员、历史、风格）
- 💿 专辑详情获取（曲目列表、发行信息）
- 📝 多源歌词搜索和展示
- 🏷️ 金属子流派分类和特点
- 📊 乐队影响力和关联推荐

### 国内平台集成
- 🎵 网易云音乐搜索和歌词获取
- 🎶 QQ音乐内容搜索
- 📚 豆瓣音乐人信息
- 🎪 演出信息聚合（秀动、大麦、摩天轮）

### 数据源策略
- 多数据源并行搜索，自动选择最佳结果
- 智能缓存机制，提高响应速度
- 容错处理，单个数据源失败不影响整体功能

## 安装使用

```bash
# 安装依赖
pip install -r requirements.txt

# 启动MCP服务器
python scripts/start_mcp.py

# 或者运行模块
python -m metal_mcp
```

## MCP配置

### 方式1: 使用启动脚本（推荐）

在你的Kiro MCP配置文件中添加：

```json
{
  "mcpServers": {
    "master-of-metal": {
      "command": "python",
      "args": ["start_mcp.py"],
      "cwd": "/path/to/master-of-metal",
      "disabled": false,
      "autoApprove": ["search_band", "get_album_info", "get_lyrics", "get_subgenres", "recommend_similar"]
    }
  }
}
```

### 方式2: 直接运行模块

```json
{
  "mcpServers": {
    "master-of-metal": {
      "command": "python",
      "args": ["-m", "metal_mcp"],
      "cwd": "/path/to/master-of-metal",
      "disabled": false,
      "autoApprove": ["search_band", "get_album_info", "get_lyrics", "get_subgenres", "recommend_similar"]
    }
  }
}
```

### 配置说明

- `cwd`: 替换为你的项目实际路径
- `autoApprove`: 自动批准的工具列表，避免每次调用都需要确认
- `disabled`: 设为 `true` 可临时禁用此MCP服务器

## 支持的工具

### 基础工具
- `search_band`: 搜索金属乐队信息
- `get_album_info`: 获取专辑详细信息
- `get_lyrics`: 多源歌词搜索（包含国内平台）
- `get_subgenres`: 获取金属子流派信息
- `recommend_similar`: 推荐相似乐队

### 国内平台工具
- `search_china_platforms`: 搜索国内音乐平台（网易云、QQ音乐、豆瓣）
- `search_china_concerts`: 搜索国内演出信息（秀动、大麦等）