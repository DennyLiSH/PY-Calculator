"""计算器应用入口点。

支持通过 python -m calculator 运行应用。
"""


def main() -> None:
    """启动计算器应用。"""
    from calculator.ui import CalculatorApp

    app = CalculatorApp()
    app.run()


if __name__ == "__main__":
    main()
