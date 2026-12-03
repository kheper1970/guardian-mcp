import os
from setuptools import setup, find_packages
setup(
    name="guardian-mcp",
    version="1.0.0",
    description="MCP server for the Guardian global risk monitoring API",
    long_description=open("README.md").read() if os.path.exists("README.md") else "MCP server for the Guardian global risk monitoring API.",
    long_description_content_type="text/markdown",
    author="Kheper",
    author_email="kheper1970@gmail.com",
    url="https://github.com/kheper1970/guardian-mcp",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=["requests"],
    entry_points={"console_scripts": ["guardian-mcp=guardian_mcp.server:main"]},
    classifiers=["Programming Language :: Python :: 3", "License :: OSI Approved :: MIT License"],
)
