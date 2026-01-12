from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="py-playwright",
    version="0.1.0",
    author="PG",
    description="Python Playwright Extensions - A comprehensive wrapper around Playwright for browser automation",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/darwinOrg/py-playwright",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
    install_requires=[
        "playwright>=1.48.0",
        "requests>=2.31.0",
        "websocket-client>=1.6.0",
    ],
    extras_require={
        "dev": [
            "pytest>=8.3.3",
        ],
    },
    entry_points={
        "console_scripts": [
            "py-playwright-download-driver=cmd.download_driver:main",
            "py-playwright-install-browsers=cmd.install_browsers:main",
        ],
    },
)