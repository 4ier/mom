# Master of Metal - 项目结构

## 📁 目录结构

```
master-of-metal/
├── 📁 metal_mcp/                    # MCP服务器核心代码
│   ├── __init__.py                  # 模块初始化
│   ├── __main__.py                  # 主入口
│   ├── server.py                    # MCP服务器实现
│   ├── metal_api.py                 # 金属音乐API
│   ├── data_sources.py              # 数据源集成
│   ├── china_sources.py             # 国内平台数据源
│   └── improved_lyrics.py           # 改进的歌词搜索
│
├── 📁 docs/                         # 项目文档
│   ├── README.md                    # 项目主文档
│   ├── QUICKSTART.md                # 快速开始指南
│   ├── DEPLOYMENT.md                # 部署指南
│   ├── LYRICS_SEARCH_IMPROVEMENT.md # 歌词搜索改进报告
│   └── examples.md                  # 使用示例
│
├── 📁 scripts/                      # 实用脚本
│   ├── start_mcp.py                 # MCP服务器启动脚本
│   ├── get_vektor_complete_discography.py  # Vektor作品集收集
│   ├── create_vektor_complete_lyrics_with_translation.py  # 基础翻译
│   ├── improve_vektor_translation.py       # 专业翻译
│   └── get_vektor_lyrics.py         # 单独歌词获取
│
├── 📁 tests/                        # 测试文件
│   ├── test_mcp.py                  # MCP基础功能测试
│   ├── test_china_sources.py        # 国内数据源测试
│   ├── test_improved_lyrics.py      # 改进歌词搜索测试
│   └── verify_mcp.py                # MCP验证脚本
│
├── 📁 examples/                     # 配置示例
│   ├── .env.example                 # 环境变量示例
│   ├── kiro-config-ready.json       # Kiro配置示例
│   └── kiro-mcp-config.json         # MCP配置示例
│
├── 📁 vektor_project/               # Vektor项目成果
│   ├── VEKTOR_PROJECT_SUMMARY.md    # 项目总结
│   ├── Vektor_Complete_Discography_Professional_CN.md  # 专业版歌词集
│   ├── Vektor_Complete_Discography_Lyrics_CN.md        # 基础版歌词集
│   ├── Vektor_Black_Future_Complete_Lyrics.md          # Black Future专辑
│   ├── Vektor_Black_Future_Links.md                    # 快速链接
│   ├── Vektor_Black_Future_Lyrics.md                   # 早期版本
│   └── vektor_lyrics_data.json                         # 原始数据
│
├── 📁 data/                         # 数据文件 (空目录，用于存放数据)
├── 📁 output/                       # 输出文件 (空目录，用于生成文件)
│
├── requirements.txt                 # Python依赖
├── setup.py                        # 安装脚本
└── PROJECT_STRUCTURE.md             # 本文档
```

## 📋 文件说明

### 🔧 核心模块 (`metal_mcp/`)

| 文件 | 功能 | 说明 |
|------|------|------|
| `server.py` | MCP服务器 | 主要的MCP工具实现 |
| `metal_api.py` | 金属音乐API | 核心业务逻辑 |
| `improved_lyrics.py` | 歌词搜索 | 改进的多源歌词搜索 |
| `data_sources.py` | 数据源 | 国外数据源集成 |
| `china_sources.py` | 国内数据源 | 中国音乐平台集成 |

### 📚 文档 (`docs/`)

| 文件 | 内容 | 用途 |
|------|------|------|
| `README.md` | 项目介绍 | 项目主页和功能说明 |
| `QUICKSTART.md` | 快速开始 | 5分钟快速部署指南 |
| `DEPLOYMENT.md` | 部署指南 | 详细的部署和配置说明 |
| `LYRICS_SEARCH_IMPROVEMENT.md` | 改进报告 | 歌词搜索功能改进详情 |

### 🛠️ 脚本 (`scripts/`)

| 脚本 | 功能 | 使用场景 |
|------|------|----------|
| `start_mcp.py` | 启动MCP服务器 | 日常使用 |
| `get_vektor_complete_discography.py` | 收集Vektor歌词 | 数据收集 |
| `improve_vektor_translation.py` | 专业翻译 | 文档生成 |

### 🧪 测试 (`tests/`)

| 测试文件 | 测试内容 | 目的 |
|----------|----------|------|
| `test_mcp.py` | MCP基础功能 | 验证核心功能 |
| `test_improved_lyrics.py` | 歌词搜索 | 验证搜索改进 |
| `verify_mcp.py` | 整体验证 | 部署前检查 |

### 🎸 Vektor项目 (`vektor_project/`)

| 文件 | 内容 | 特色 |
|------|------|------|
| `Vektor_Complete_Discography_Professional_CN.md` | 专业版歌词集 | 完整翻译，推荐使用 |
| `VEKTOR_PROJECT_SUMMARY.md` | 项目总结 | 成果展示和统计 |
| `vektor_lyrics_data.json` | 原始数据 | 用于后续处理 |

## 🚀 使用指南

### 快速开始
```bash
# 1. 启动MCP服务器
python scripts/start_mcp.py

# 2. 运行测试验证
python tests/verify_mcp.py

# 3. 查看Vektor项目成果
open vektor_project/Vektor_Complete_Discography_Professional_CN.md
```

### 开发和测试
```bash
# 运行所有测试
python tests/test_mcp.py
python tests/test_improved_lyrics.py
python tests/test_china_sources.py

# 验证功能
python tests/verify_mcp.py
```

### 配置Kiro
```bash
# 复制配置文件
cp examples/kiro-config-ready.json ~/.kiro/settings/mcp.json

# 或者参考配置示例
cat examples/kiro-mcp-config.json
```

## 📊 项目统计

### 代码统计
- **Python文件**: 15个
- **文档文件**: 12个
- **配置文件**: 3个
- **数据文件**: 1个

### 功能模块
- ✅ **MCP服务器**: 7个工具
- ✅ **歌词搜索**: 5个数据源
- ✅ **国内平台**: 3个平台集成
- ✅ **翻译系统**: 100+专业词汇

### Vektor项目成果
- ✅ **4张专辑**: 完整收录
- ✅ **31首歌曲**: 30首成功获取 (96.8%)
- ✅ **专业翻译**: 中英对照
- ✅ **58KB文档**: 完整的歌词集

## 🎯 目录优势

### 清晰分类
- **功能模块化**: 核心代码、文档、测试分离
- **项目独立**: Vektor项目有独立目录
- **配置集中**: 所有配置示例在examples目录

### 易于维护
- **文档完整**: 每个目录都有明确说明
- **测试覆盖**: 主要功能都有对应测试
- **脚本化**: 常用操作都有对应脚本

### 用户友好
- **快速上手**: QUICKSTART.md提供快速指南
- **深入了解**: 详细文档支持深度使用
- **示例丰富**: 配置和使用示例完整

---

## 🔄 维护建议

### 添加新功能
1. 核心代码放在 `metal_mcp/`
2. 相关脚本放在 `scripts/`
3. 测试文件放在 `tests/`
4. 文档更新放在 `docs/`

### 新项目
1. 在根目录创建项目文件夹
2. 参考 `vektor_project/` 的结构
3. 更新 `PROJECT_STRUCTURE.md`

### 数据管理
1. 原始数据放在 `data/`
2. 生成文件放在 `output/`
3. 重要成果放在对应项目目录

---

*项目结构整理 - 2025年1月*  
*整理后的目录更加清晰、易于维护和使用*