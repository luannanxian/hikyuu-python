"""
Hikyuu Pure Python Framework
纯Python实现的hikyuu量化交易框架

这是hikyuu框架的纯Python实现版本，旨在提供：
- 简化的部署体验（无需C++编译）
- 完整的Python调试能力
- 与Python生态系统的无缝集成
- 保持与原hikyuu API的兼容性

主要组件:
- core: 核心数据结构 (KRecord, KData, Stock等)
- indicator: 技术指标库
- trade_sys: 交易系统组件
- data_driver: 数据驱动层
- utilities: 工具函数

作者: fasiondog & Claude
许可: Apache License 2.0
"""

__version__ = "0.1.0"
__author__ = "fasiondog & Claude"

# 导入核心组件
from .core import *
from .indicator import *
from .utilities import *

__all__ = [
    '__version__',
    '__author__',
]