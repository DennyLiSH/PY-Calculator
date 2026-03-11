"""测试表达式求值器。"""

import pytest
from decimal import Decimal
import math

from calculator.core import (
    ExpressionEvaluator,
    DivisionByZeroError,
    InvalidExpressionError,
    UndefinedVariableError,
    UndefinedFunctionError,
)


class TestExpressionEvaluator:
    """ExpressionEvaluator 测试。"""

    # === 基本运算测试 ===

    def test_basic_addition_returns_correct_result(
        self, evaluator: ExpressionEvaluator
    ) -> None:
        """测试加法。"""
        result = evaluator.evaluate("2 + 3")
        assert result == Decimal("5")

    def test_basic_subtraction_returns_correct_result(
        self, evaluator: ExpressionEvaluator
    ) -> None:
        """测试减法。"""
        result = evaluator.evaluate("10 - 4")
        assert result == Decimal("6")

    def test_basic_multiplication_returns_correct_result(
        self, evaluator: ExpressionEvaluator
    ) -> None:
        """测试乘法。"""
        result = evaluator.evaluate("6 * 7")
        assert result == Decimal("42")

    def test_basic_division_returns_correct_result(
        self, evaluator: ExpressionEvaluator
    ) -> None:
        """测试除法。"""
        result = evaluator.evaluate("20 / 4")
        assert result == Decimal("5")

    def test_modulo_returns_correct_result(
        self, evaluator: ExpressionEvaluator
    ) -> None:
        """测试取模。"""
        result = evaluator.evaluate("17 % 5")
        assert result == Decimal("2")

    def test_power_returns_correct_result(self, evaluator: ExpressionEvaluator) -> None:
        """测试幂运算。"""
        result = evaluator.evaluate("2 ** 3")
        assert result == Decimal("8")

    def test_power_with_caret_syntax(self, evaluator: ExpressionEvaluator) -> None:
        """测试使用 ^ 符号的幂运算。"""
        result = evaluator.evaluate("2 ^ 3")
        assert result == Decimal("8")

    def test_floor_division_returns_correct_result(
        self, evaluator: ExpressionEvaluator
    ) -> None:
        """测试整除。"""
        result = evaluator.evaluate("17 // 5")
        assert result == Decimal("3")

    # === 运算符优先级测试 ===

    def test_operator_precedence(self, evaluator: ExpressionEvaluator) -> None:
        """测试运算符优先级。"""
        result = evaluator.evaluate("2 + 3 * 4")
        assert result == Decimal("14")  # 不是 20

    def test_parentheses_override_precedence(
        self, evaluator: ExpressionEvaluator
    ) -> None:
        """测试括号改变优先级。"""
        result = evaluator.evaluate("(2 + 3) * 4")
        assert result == Decimal("20")

    def test_nested_parentheses(self, evaluator: ExpressionEvaluator) -> None:
        """测试嵌套括号。"""
        result = evaluator.evaluate("((2 + 3) * (4 - 1))")
        assert result == Decimal("15")

    # === 一元运算符测试 ===

    def test_unary_plus(self, evaluator: ExpressionEvaluator) -> None:
        """测试一元加号。"""
        result = evaluator.evaluate("+5")
        assert result == Decimal("5")

    def test_unary_minus(self, evaluator: ExpressionEvaluator) -> None:
        """测试一元减号。"""
        result = evaluator.evaluate("-5")
        assert result == Decimal("-5")

    def test_multiple_unary_operators(self, evaluator: ExpressionEvaluator) -> None:
        """测试多个一元运算符。"""
        result = evaluator.evaluate("--5")
        assert result == Decimal("5")

    # === 科学函数测试 ===

    @pytest.mark.parametrize(
        "expression,expected",
        [
            ("sqrt(16)", 4),
            ("sqrt(2)", math.sqrt(2)),
            ("abs(-5)", 5),
            ("abs(5)", 5),
            ("factorial(5)", 120),
            ("floor(3.7)", 3),
            ("ceil(3.2)", 4),
        ],
    )
    def test_basic_functions(
        self,
        evaluator: ExpressionEvaluator,
        expression: str,
        expected: float,
    ) -> None:
        """测试基本函数。"""
        result = evaluator.evaluate(expression)
        assert abs(float(result) - expected) < 0.0001

    def test_sin_function(self, evaluator: ExpressionEvaluator) -> None:
        """测试正弦函数（角度模式）。"""
        evaluator.angle_mode = "degrees"
        result = evaluator.evaluate("sin(0)")
        assert abs(float(result)) < 0.0001

    def test_cos_function(self, evaluator: ExpressionEvaluator) -> None:
        """测试余弦函数（角度模式）。"""
        evaluator.angle_mode = "degrees"
        result = evaluator.evaluate("cos(0)")
        assert abs(float(result) - 1) < 0.0001

    def test_log_function(self, evaluator: ExpressionEvaluator) -> None:
        """测试以 10 为底的对数。"""
        result = evaluator.evaluate("log(100)")
        assert abs(float(result) - 2) < 0.0001

    def test_ln_function(self, evaluator: ExpressionEvaluator) -> None:
        """测试自然对数。"""
        result = evaluator.evaluate("ln(e)")
        assert abs(float(result) - 1) < 0.0001

    # === 常量测试 ===

    def test_pi_constant(self, evaluator: ExpressionEvaluator) -> None:
        """测试 pi 常量。"""
        result = evaluator.evaluate("pi")
        assert abs(float(result) - math.pi) < 0.0001

    def test_e_constant(self, evaluator: ExpressionEvaluator) -> None:
        """测试 e 常量。"""
        result = evaluator.evaluate("e")
        assert abs(float(result) - math.e) < 0.0001

    # === 错误处理测试 ===

    def test_division_by_zero_raises_error(
        self, evaluator: ExpressionEvaluator
    ) -> None:
        """测试除以零抛出异常。"""
        with pytest.raises(DivisionByZeroError):
            evaluator.evaluate("1 / 0")

    def test_invalid_expression_raises_error(
        self, evaluator: ExpressionEvaluator
    ) -> None:
        """测试无效表达式抛出异常。"""
        with pytest.raises(InvalidExpressionError):
            evaluator.evaluate("2 + * 3")

    def test_empty_expression_raises_error(
        self, evaluator: ExpressionEvaluator
    ) -> None:
        """测试空表达式抛出异常。"""
        with pytest.raises(InvalidExpressionError):
            evaluator.evaluate("")

    def test_undefined_variable_raises_error(
        self, evaluator: ExpressionEvaluator
    ) -> None:
        """测试未定义变量抛出异常。"""
        with pytest.raises(UndefinedVariableError):
            evaluator.evaluate("x + 1")

    def test_undefined_function_raises_error(
        self, evaluator: ExpressionEvaluator
    ) -> None:
        """测试未定义函数抛出异常。"""
        with pytest.raises(UndefinedFunctionError):
            evaluator.evaluate("unknown(5)")

    # === 精度测试 ===

    def test_decimal_precision(self, evaluator: ExpressionEvaluator) -> None:
        """测试 Decimal 精度。"""
        result = evaluator.evaluate("0.1 + 0.2")
        assert result == Decimal("0.3")

    def test_large_numbers(self, evaluator: ExpressionEvaluator) -> None:
        """测试大数运算。"""
        result = evaluator.evaluate("1000000 * 1000000")
        assert result == Decimal("1000000000000")

    # === 角度模式测试 ===

    def test_angle_mode_degrees(self, evaluator: ExpressionEvaluator) -> None:
        """测试角度模式。"""
        evaluator.angle_mode = "degrees"
        result = evaluator.evaluate("sin(90)")
        assert abs(float(result) - 1) < 0.0001

    def test_angle_mode_radians(self, evaluator: ExpressionEvaluator) -> None:
        """测试弧度模式。"""
        evaluator.angle_mode = "radians"
        result = evaluator.evaluate("sin(1.5707963267948966)")
        assert abs(float(result) - 1) < 0.0001

    # === 验证方法测试 ===

    def test_validate_valid_expression(self, evaluator: ExpressionEvaluator) -> None:
        """测试验证有效表达式。"""
        assert evaluator.validate("2 + 2") is True

    def test_validate_invalid_expression(self, evaluator: ExpressionEvaluator) -> None:
        """测试验证无效表达式。"""
        assert evaluator.validate("2 + * 3") is False
