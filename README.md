# Master of Metal (MoM) 🎸

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![MCP Compatible](https://img.shields.io/badge/MCP-Compatible-green.svg)](https://modelcontextprotocol.io/)

**让你的AI说金属语言** - 专门为金属音乐设计的MCP (Model Context Protocol) 工具

## 🎯 项目概述

Master of Metal 是一个专业的金属音乐MCP工具，为AI助手提供丰富的金属音乐知识和功能。项目包含完整的歌词搜索系统、乐队信息查询、专辑详情获取等功能，并特别包含了Vektor乐队的完整作品集专业翻译。

### ✨ 核心功能

- 🎵 **多源歌词搜索** - 集成5个数据源，智能选择最佳结果
- 🎸 **乐队信息查询** - 成员、历史、风格详细信息  
- 💿 **专辑详情获取** - 曲目列表、发行信息
- 🏷️ **金属子流派分类** - 专业的流派知识库
- 📊 **相似乐队推荐** - 基于风格的智能推荐
- 🇨🇳 **国内平台集成** - 网易云、QQ音乐、豆瓣等
- 📝 **专业歌词翻译** - Vektor完整作品集中英对照

## 🚀 快速开始

### 安装依赖

```bash
git clone https://github.com/4ier/mom.git
cd mom
pip install -r requirements.txt
```

### 启动MCP服务器

```bash
python scripts/start_mcp.py
```

### 配置Kiro

将以下配置添加到你的Kiro MCP配置文件：

```json
{
  "mcpServers": {
    "master-of-metal": {
      "command": "python",
      "args": ["scripts/start_mcp.py"],
      "cwd": "/path/to/mom",
      "disabled": false,
      "autoApprove": [
        "search_band",
        "get_album_info", 
        "get_lyrics",
        "get_subgenres",
        "recommend_similar",
        "search_china_platforms",
        "search_china_concerts"
      ]
    }
  }
}
```

### 开始使用

在Kiro中询问：
```
请帮我查找Metallica乐队的信息，并推荐一些相似的乐队
```

## 📁 项目结构

```
mom/
├── 📁 metal_mcp/          # MCP服务器核心代码
├── 📁 docs/               # 项目文档
├── 📁 scripts/            # 实用脚本
├── 📁 tests/              # 测试文件
├── 📁 examples/           # 配置示例
├── 📁 vektor_project/     # Vektor项目成果
└── 📁 data/               # 数据文件
```

详细结构说明请查看 [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

## 🎸 特色项目：Vektor完整作品集

### 项目亮点
- **4张专辑** 完整收录
- **31首歌曲** (30首成功获取，96.8%成功率)  
- **专业中英对照翻译** - 手工精译，保持诗意
- **详细主题分析** - 科幻、哲学概念深度解读

### 查看成果
- [Vektor专业版歌词集](vektor_project/Vektor_Complete_Discography_Professional_CN.md)
- [手工翻译版本](vektor_project/Vektor_Manual_Translation_Professional.md)
- [项目总结](vektor_project/VEKTOR_PROJECT_SUMMARY.md)

## 🛠️ 支持的MCP工具

### 基础工具
- `search_band` - 搜索金属乐队信息
- `get_album_info` - 获取专辑详细信息
- `get_lyrics` - 多源歌词搜索
- `get_subgenres` - 获取金属子流派信息
- `recommend_similar` - 推荐相似乐队

### 国内平台工具
- `search_china_platforms` - 搜索国内音乐平台
- `search_china_concerts` - 搜索国内演出信息

## 🧪 测试验证

```bash
# 运行基础测试
python tests/test_mcp.py

# 测试歌词搜索
python tests/test_improved_lyrics.py

# 验证整体功能
python tests/verify_mcp.py
```

## 📚 文档导航

| 文档 | 内容 | 适用人群 |
|------|------|----------|
| [快速开始](docs/QUICKSTART.md) | 5分钟部署指南 | 新用户 |
| [部署指南](docs/DEPLOYMENT.md) | 详细配置说明 | 开发者 |
| [使用示例](docs/examples.md) | 功能演示 | 所有用户 |
| [改进报告](docs/LYRICS_SEARCH_IMPROVEMENT.md) | 技术改进详情 | 技术人员 |

## 🎵 使用示例

### 基础查询
```
# 乐队信息
请介绍一下Metallica乐队

# 歌词搜索  
帮我找Enter Sandman的歌词

# 流派介绍
请介绍Thrash Metal这个金属子流派
```

### 国内平台查询
```
# 搜索国内平台
在网易云和QQ音乐上搜索Beyond乐队

# 演出信息
查找Metallica在北京的演出信息
```

## 🔧 技术特色

- **多数据源并行搜索** - 提高成功率和准确性
- **智能容错机制** - 单个数据源失败不影响整体
- **专业词汇翻译** - 100+金属音乐专业术语
- **模块化设计** - 易于扩展和维护

## 🤝 贡献指南

欢迎提交Issue和Pull Request！

### 开发环境设置

```bash
# 克隆项目
git clone https://github.com/4ier/mom.git
cd mom

# 安装依赖
pip install -r requirements.txt

# 运行测试
python tests/verify_mcp.py
```

### 贡献类型

- 🐛 **Bug修复** - 修复现有功能问题
- ✨ **新功能** - 添加新的MCP工具或数据源
- 📝 **文档改进** - 完善文档和示例
- 🌍 **翻译贡献** - 添加更多乐队的歌词翻译
- 🎸 **数据源扩展** - 集成更多音乐平台

### 提交规范

请遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

```
feat: 添加新的歌词搜索数据源
fix: 修复国内平台搜索问题  
docs: 更新README文档
```

## 📄 许可证

本项目采用 [MIT License](LICENSE)。

歌词内容版权归原作者所有，仅供学习研究使用。

## 🎯 项目状态

- ✅ **MCP服务器**: 完全功能
- ✅ **歌词搜索**: 96.8%成功率
- ✅ **国内平台**: 基础集成
- ✅ **文档**: 完整覆盖
- ✅ **测试**: 全面验证
- ✅ **Vektor翻译**: 专业完成

## 🌟 Star History

如果这个项目对你有帮助，请给个Star支持！⭐

## 📞 联系方式

- **Issues**: [GitHub Issues](https://github.com/4ier/mom/issues)
- **Discussions**: [GitHub Discussions](https://github.com/4ier/mom/discussions)

---

**让AI说金属语言，让金属跨越语言障碍！** 🤘

*Master of Metal - 2025年1月*