from setuptools import setup, find_packages

setup(
    name="money",
    version="0.1.0",
    description="Stock trading toolkit leveraging broker APIs",
    author="",
    python_requires=">=3.10",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "requests>=2.31.0",
        "alpaca-trade-api>=3.0.0",
        "python-dotenv>=1.0.0",
        "pandas>=2.0.0",
    ],
    entry_points={
        "console_scripts": [
            "money=money.cli:main",
        ],
    },
)
