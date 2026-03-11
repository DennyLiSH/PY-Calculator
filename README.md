配置：vscode + claude code + 百炼GLM5


以下均为 AI 生成。

> # Python Calculator
> 
> 一个跨平台的 GUI 计算器应用，使用 Python 3.14+ 和 tkinter 开发。
> 
> ## 功能特性
> 
> - **基本运算**: 加、减、乘、除、取模、幂运算
> - **科学计算**: sin, cos, tan, sqrt, log, ln, factorial 等
> - **内存功能**: M+ (加), M- (减), MR (召回), MC (清除)
> - **计算历史**: 保存计算记录，点击可复用
> - **双主题支持**: 亮色/暗色主题切换
> - **键盘快捷键**: 支持数字键、运算符和功能快捷键
> - **跨平台**: Windows / macOS / Linux
> 
> ## 快速开始
> 
> ### 环境要求
> 
> - Python 3.14+
> - uv (推荐的包管理器)
> 
> ### 安装
> 
> ```bash
> # 克隆项目
> git clone <repository-url>
> cd PY-Calculator
> 
> # 安装依赖
> uv sync
> ```
> 
> ### 运行
> 
> ```bash
> # 使用 uv 运行
> uv run python -m calculator
> 
> # 或者进入虚拟环境后运行
> uv shell
> python -m calculator
> ```
> 
> ## 键盘快捷键
> 
> | 快捷键 | 功能 |
> |--------|------|
> | 0-9, . | 数字输入 |
> | +, -, *, / | 运算符 |
> | Enter / = | 计算结果 |
> | Escape | 清除 |
> | Backspace | 删除最后字符 |
> | Ctrl+T | 切换主题 |
> | Ctrl+H | 切换历史面板 |
> | F9 | 切换科学模式 |
> | Ctrl+C | 复制结果 |
> | Ctrl+V | 粘贴 |
> 
> ## 开发
> 
> ### 运行测试
> 
> ```bash
> uv run pytest -v --cov=src/calculator
> ```
> 
> ### 代码检查
> 
> ```bash
> uv run ruff check .
> uv run ruff format . --check
> uv run mypy src/
> ```
> 
> ## 项目结构
> 
> ```
> py-calculator/
> ├── src/calculator/
> │   ├── core/           # 核心逻辑 (无 UI 依赖)
> │   │   ├── evaluator.py    # 表达式求值 (AST)
> │   │   ├── memory.py       # 内存管理
> │   │   └── history.py      # 历史记录
> │   ├── ui/             # UI 组件
> │   │   ├── app.py          # 主应用
> │   │   ├── display.py      # 显示区
> │   │   ├── buttons.py      # 按钮网格
> │   │   └── keyboard.py     # 键盘处理
> │   ├── theme/          # 主题管理
> │   ├── config/         # 配置管理
> │   └── utils/          # 工具函数
> ├── tests/              # 测试
> ├── pyproject.toml
> └── README.md
> ```
> 
> ## 技术特点
> 
> - **安全求值**: 使用 AST 解析而非 `eval()`，防止代码注入
> - **精确计算**: 使用 `Decimal` 避免浮点数误差
> - **类型安全**: 完整的类型注解，通过 mypy strict 检查
> - **测试覆盖**: 核心模块测试覆盖率 >80%
> 
> ## 许可证
> 
> MIT License (AI写的，不作数)