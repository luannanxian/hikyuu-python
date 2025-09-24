#!/usr/bin/env python
# -*- coding: utf-8 -*-

from setuptools import setup, find_packages
import sys

# 检查Python版本
if sys.version_info < (3, 8):
    raise RuntimeError("hikyuu_pure requires Python 3.8 or later")

# 读取README文件
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# 读取requirements
with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="hikyuu_pure",
    version="0.1.0",
    author="fasiondog & Claude",
    author_email="luannanxian@gmail.com",
    description="Pure Python implementation of Hikyuu Quant Framework",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/luannanxian/hikyuu-python",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Financial and Insurance Industry",
        "License :: OSI Approved :: Apache Software License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Office/Business :: Financial :: Investment",
        "Topic :: Scientific/Engineering :: Mathematics",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov>=4.0",
            "black>=23.0",
            "isort>=5.10",
            "flake8>=5.0",
            "mypy>=1.0",
            "pre-commit>=3.0",
        ],
        "performance": [
            "numba>=0.58",
            "cython>=3.0",
        ],
        "docs": [
            "sphinx>=7.0",
            "sphinx-rtd-theme>=1.3",
            "myst-parser>=2.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "hikyuu-convert=hikyuu_pure.utils.migration:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)