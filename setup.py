#!/usr/bin/env python3
"""
Setup script for SPX Prediction Interview Project
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="spx-prediction-interview",
    version="1.0.0",
    author="GJunjie",
    author_email="",
    description="A quantitative finance project for SPX prediction using advanced statistical methods",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/gjunjie/spx-prediction-interview",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Financial and Insurance Industry",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Office/Business :: Financial :: Investment",
        "Topic :: Scientific/Engineering :: Mathematics",
        "Topic :: Scientific/Engineering :: Information Analysis",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
            "black>=21.0",
            "flake8>=3.8",
            "mypy>=0.800",
        ],
        "docs": [
            "sphinx>=4.0",
            "sphinx-rtd-theme>=1.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "spx-prediction=main:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords="finance, statistics, spx, prediction, ewma, covariance, risk",
    project_urls={
        "Bug Reports": "https://github.com/gjunjie/spx-prediction-interview/issues",
        "Source": "https://github.com/gjunjie/spx-prediction-interview",
        "Documentation": "https://github.com/gjunjie/spx-prediction-interview#readme",
    },
)
