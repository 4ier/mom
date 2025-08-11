# Contributing to Master of Metal 🎸

感谢你对Master of Metal项目的关注！我们欢迎各种形式的贡献。

## 🤝 贡献方式

### 1. 报告Bug
- 使用 [GitHub Issues](https://github.com/4ier/mom/issues) 报告bug
- 请提供详细的复现步骤
- 包含错误信息和环境信息

### 2. 功能建议
- 通过 [GitHub Issues](https://github.com/4ier/mom/issues) 提出新功能建议
- 详细描述功能需求和使用场景
- 欢迎提供设计思路

### 3. 代码贡献
- Fork项目到你的GitHub账户
- 创建功能分支: `git checkout -b feature/amazing-feature`
- 提交更改: `git commit -m 'feat: add amazing feature'`
- 推送分支: `git push origin feature/amazing-feature`
- 创建Pull Request

### 4. 文档改进
- 修正文档中的错误
- 添加使用示例
- 翻译文档到其他语言

### 5. 翻译贡献
- 添加更多乐队的歌词翻译
- 改进现有翻译质量
- 提供其他语言版本

## 📋 开发指南

### 环境设置

```bash
# 克隆项目
git clone https://github.com/4ier/mom.git
cd mom

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 运行测试
python tests/verify_mcp.py
```

### 代码规范

#### Python代码风格
- 遵循 [PEP 8](https://pep8.org/) 规范
- 使用有意义的变量和函数名
- 添加适当的注释和文档字符串

#### 提交信息规范
使用 [Conventional Commits](https://www.conventionalcommits.org/) 格式：

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

**类型说明**：
- `feat`: 新功能
- `fix`: Bug修复
- `docs`: 文档更新
- `style`: 代码格式调整
- `refactor`: 代码重构
- `test`: 测试相关
- `chore`: 构建过程或辅助工具的变动

**示例**：
```
feat(lyrics): 添加Genius API集成
fix(search): 修复国内平台搜索超时问题
docs(readme): 更新安装说明
```

### 测试要求

#### 运行测试
```bash
# 基础功能测试
python tests/test_mcp.py

# 歌词搜索测试
python tests/test_improved_lyrics.py

# 完整验证
python tests/verify_mcp.py
```

#### 添加新测试
- 为新功能添加相应测试
- 确保测试覆盖率
- 测试文件放在 `tests/` 目录

### 项目结构

```
mom/
├── metal_mcp/          # 核心MCP代码
│   ├── server.py       # MCP服务器
│   ├── metal_api.py    # 主要API
│   └── ...
├── scripts/            # 实用脚本
├── tests/              # 测试文件
├── docs/               # 文档
├── examples/           # 配置示例
└── vektor_project/     # Vektor项目成果
```

## 🎯 贡献领域

### 1. 核心功能
- **MCP工具扩展** - 添加新的音乐查询工具
- **数据源集成** - 集成更多音乐平台API
- **搜索算法优化** - 改进歌词搜索准确性
- **缓存机制** - 提高响应速度

### 2. 国际化
- **多语言支持** - 添加其他语言界面
- **本地化适配** - 适配不同地区的音乐平台
- **文化背景** - 添加不同文化的音乐知识

### 3. 翻译项目
- **更多乐队** - 扩展到其他金属乐队
- **翻译质量** - 改进现有翻译
- **注释说明** - 添加文化和技术背景解释

### 4. 用户体验
- **文档完善** - 改进使用说明
- **示例丰富** - 添加更多使用案例
- **错误处理** - 优化错误信息和处理

### 5. 技术架构
- **性能优化** - 提高系统性能
- **安全性** - 加强数据安全保护
- **可扩展性** - 改进系统架构设计

## 🏷️ Issue标签说明

- `bug` - 程序错误
- `enhancement` - 功能增强
- `documentation` - 文档相关
- `good first issue` - 适合新手的问题
- `help wanted` - 需要帮助
- `translation` - 翻译相关
- `mcp` - MCP功能相关
- `lyrics` - 歌词相关
- `api` - API相关

## 📝 Pull Request指南

### PR检查清单
- [ ] 代码遵循项目规范
- [ ] 添加了必要的测试
- [ ] 更新了相关文档
- [ ] 测试全部通过
- [ ] 提交信息符合规范

### PR模板
```markdown
## 变更类型
- [ ] Bug修复
- [ ] 新功能
- [ ] 文档更新
- [ ] 代码重构

## 变更描述
简要描述你的更改...

## 测试
描述你如何测试这些更改...

## 相关Issue
关闭 #(issue编号)
```

## 🎸 特殊贡献

### Vektor翻译项目
如果你想为Vektor翻译项目贡献：

1. **翻译质量要求**：
   - 准确传达原意
   - 保持诗意美感
   - 考虑文化背景

2. **格式要求**：
   - 中英文对照
   - 合理断句排版
   - 添加必要注释

3. **提交流程**：
   - 在 `vektor_project/` 目录下工作
   - 遵循现有格式
   - 提供翻译说明

## 🌟 认可贡献者

我们会在以下地方认可贡献者：
- README.md 贡献者列表
- 发布说明
- 项目文档

## 📞 联系方式

如有疑问，请通过以下方式联系：
- GitHub Issues
- GitHub Discussions
- 项目维护者

---

**感谢你为让AI说金属语言做出的贡献！** 🤘

*Master of Metal Contributing Guide - 2025年1月*