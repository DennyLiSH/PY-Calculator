"""表达式求值引擎。

使用 AST 安全解析和求值数学表达式，避免使用 eval()。
支持基本运算符、科学函数和常量。
"""

import ast
import math
from collections.abc import Callable
from decimal import Decimal, InvalidOperation
from typing import Any

from .exceptions import (
    CalculatorError,
    DivisionByZeroError,
    InvalidExpressionError,
    UndefinedFunctionError,
    UndefinedVariableError,
)


class ExpressionEvaluator:
    """安全表达式求值器。

    使用 AST 遍历安全地求值数学表达式，支持：
    - 基本运算符: +, -, *, /, %, **, //
    - 科学函数: sin, cos, tan, sqrt, log, ln, exp, factorial, abs
    - 常量: pi, e
    - 括号和运算符优先级

    Examples:
        >>> evaluator = ExpressionEvaluator()
        >>> evaluator.evaluate("2 + 3 * 4")
        Decimal('14')
        >>> evaluator.evaluate("sqrt(16)")
        Decimal('4')
    """

    # 支持的二元运算符
    BINARY_OPERATORS: dict[
        type[ast.operator], Callable[[Decimal, Decimal], Decimal]
    ] = {
        ast.Add: lambda a, b: a + b,
        ast.Sub: lambda a, b: a - b,
        ast.Mult: lambda a, b: a * b,
        ast.Div: lambda a, b: a / b,
        ast.Mod: lambda a, b: a % b,
        ast.Pow: lambda a, b: a**b,
        ast.FloorDiv: lambda a, b: a // b,
    }

    # 支持的一元运算符
    UNARY_OPERATORS: dict[type[ast.unaryop], Callable[[Decimal], Decimal]] = {
        ast.UAdd: lambda a: +a,
        ast.USub: lambda a: -a,
    }

    # 支持的科学函数
    FUNCTIONS: dict[str, Callable[[Any], float]] = {
        # 三角函数 (输入角度)
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "asin": math.asin,
        "acos": math.acos,
        "atan": math.atan,
        # 双曲函数
        "sinh": math.sinh,
        "cosh": math.cosh,
        "tanh": math.tanh,
        # 对数函数
        "log": math.log10,  # 以10为底
        "ln": math.log,  # 自然对数
        "log2": math.log2,
        # 其他函数
        "sqrt": math.sqrt,
        "exp": math.exp,
        "abs": abs,
        "factorial": math.factorial,
        "floor": math.floor,
        "ceil": math.ceil,
        "round": round,
    }

    # 支持的常量
    CONSTANTS: dict[str, Decimal] = {
        "pi": Decimal(str(math.pi)),
        "e": Decimal(str(math.e)),
    }

    def __init__(self, angle_mode: str = "degrees") -> None:
        """初始化求值器。

        Args:
            angle_mode: 角度模式，"degrees" 或 "radians"。
        """
        self._angle_mode = angle_mode

    @property
    def angle_mode(self) -> str:
        """获取当前角度模式。"""
        return self._angle_mode

    @angle_mode.setter
    def angle_mode(self, mode: str) -> None:
        """设置角度模式。

        Args:
            mode: "degrees" 或 "radians"。

        Raises:
            ValueError: 如果模式无效。
        """
        if mode not in ("degrees", "radians"):
            raise ValueError(f"无效的角度模式: {mode}")
        self._angle_mode = mode

    def evaluate(self, expression: str) -> Decimal:
        """求值数学表达式。

        Args:
            expression: 要求值的数学表达式。

        Returns:
            表达式的计算结果，以 Decimal 类型返回以保证精度。

        Raises:
            InvalidExpressionError: 表达式语法错误。
            DivisionByZeroError: 除以零。
            UndefinedVariableError: 使用了未定义的变量。
            UndefinedFunctionError: 使用了未定义的函数。
        """
        if not expression or not expression.strip():
            raise InvalidExpressionError(expression, "表达式为空")

        # 预处理表达式：替换 ^ 为 **
        expression = expression.replace("^", "**")

        try:
            tree = ast.parse(expression, mode="eval")
        except SyntaxError as e:
            raise InvalidExpressionError(expression, f"语法错误: {e}") from e

        try:
            result = self._evaluate_node(tree.body)
            return Decimal(str(result))
        except InvalidOperation as e:
            raise InvalidExpressionError(expression, f"无效操作: {e}") from e
        except ZeroDivisionError as e:
            raise DivisionByZeroError(expression) from e
        except (ValueError, OverflowError) as e:
            raise InvalidExpressionError(expression, str(e)) from e

    def _evaluate_node(self, node: ast.AST) -> float | Decimal:
        """递归求值 AST 节点。

        Args:
            node: AST 节点。

        Returns:
            节点的求值结果。

        Raises:
            InvalidExpressionError: 不支持的操作。
            UndefinedVariableError: 未定义的变量。
            UndefinedFunctionError: 未定义的函数。
        """
        if isinstance(node, ast.Constant):
            return self._evaluate_constant(node)

        if isinstance(node, ast.BinOp):
            return self._evaluate_binop(node)

        if isinstance(node, ast.UnaryOp):
            return self._evaluate_unaryop(node)

        if isinstance(node, ast.Call):
            return self._evaluate_call(node)

        if isinstance(node, ast.Name):
            return self._evaluate_name(node)

        if isinstance(node, ast.Compare):
            return self._evaluate_compare(node)

        raise InvalidExpressionError("", f"不支持的操作类型: {type(node).__name__}")

    def _evaluate_constant(self, node: ast.Constant) -> float | Decimal:
        """求值常量节点。"""
        value = node.value
        if isinstance(value, (int, float)):
            return Decimal(str(value))
        raise InvalidExpressionError("", f"不支持的常量类型: {type(value).__name__}")

    def _evaluate_binop(self, node: ast.BinOp) -> Decimal:
        """求值二元运算节点。"""
        left = Decimal(str(self._evaluate_node(node.left)))
        right = Decimal(str(self._evaluate_node(node.right)))

        op_type = type(node.op)
        if op_type not in self.BINARY_OPERATORS:
            raise InvalidExpressionError("", f"不支持的运算符: {op_type.__name__}")

        # 特殊处理除法，检查除零
        if op_type == ast.Div and right == 0:
            raise DivisionByZeroError("")

        return self.BINARY_OPERATORS[op_type](left, right)

    def _evaluate_unaryop(self, node: ast.UnaryOp) -> Decimal:
        """求值一元运算节点。"""
        operand = Decimal(str(self._evaluate_node(node.operand)))

        op_type = type(node.op)
        if op_type not in self.UNARY_OPERATORS:
            raise InvalidExpressionError("", f"不支持的一元运算符: {op_type.__name__}")

        return self.UNARY_OPERATORS[op_type](operand)

    def _evaluate_call(self, node: ast.Call) -> float | Decimal:
        """求值函数调用节点。"""
        if not isinstance(node.func, ast.Name):
            raise InvalidExpressionError("", "只支持简单函数调用")

        func_name = node.func.id
        if func_name not in self.FUNCTIONS:
            raise UndefinedFunctionError(func_name)

        # 求值所有参数
        args = [self._evaluate_node(arg) for arg in node.args]

        # 处理角度转换
        if func_name in ("sin", "cos", "tan") and self._angle_mode == "degrees":
            args[0] = math.radians(float(args[0]))
        elif func_name in ("asin", "acos", "atan") and self._angle_mode == "degrees":
            result = self.FUNCTIONS[func_name](float(args[0]))
            return Decimal(str(math.degrees(result)))

        try:
            # 特殊处理需要整数的函数
            if func_name in ("factorial",):
                result = self.FUNCTIONS[func_name](int(float(args[0])))
            else:
                result = self.FUNCTIONS[func_name](*args)
            return Decimal(str(result))
        except (ValueError, TypeError) as e:
            raise InvalidExpressionError("", f"函数 {func_name} 参数错误: {e}") from e

    def _evaluate_name(self, node: ast.Name) -> Decimal:
        """求值变量名节点（常量）。"""
        name = node.id
        if name in self.CONSTANTS:
            return self.CONSTANTS[name]
        raise UndefinedVariableError(name)

    def _evaluate_compare(self, node: ast.Compare) -> Decimal:
        """求值比较表达式，返回 1 或 0。"""
        left = self._evaluate_node(node.left)

        for op, comparator in zip(node.ops, node.comparators, strict=True):
            right = self._evaluate_node(comparator)

            if isinstance(op, ast.Eq):
                result = left == right
            elif isinstance(op, ast.NotEq):
                result = left != right
            elif isinstance(op, ast.Lt):
                result = left < right
            elif isinstance(op, ast.LtE):
                result = left <= right
            elif isinstance(op, ast.Gt):
                result = left > right
            elif isinstance(op, ast.GtE):
                result = left >= right
            else:
                raise InvalidExpressionError(
                    "", f"不支持的比较运算符: {type(op).__name__}"
                )

            if not result:
                return Decimal("0")

        return Decimal("1")

    def validate(self, expression: str) -> bool:
        """验证表达式语法是否正确。

        Args:
            expression: 要验证的表达式。

        Returns:
            True 如果表达式语法正确，False 否则。
        """
        try:
            self.evaluate(expression)
            return True
        except CalculatorError:
            return False


__all__ = ["ExpressionEvaluator"]
