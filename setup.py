#!/usr/bin/env python3
"""
ملف الإعداد لـ Project Template Generator
يقوم بتثبيت التطبيق وإعداده للاستخدام العام
"""

from setuptools import setup, find_packages
import os

# قراءة وصف المشروع
def read_long_description():
    here = os.path.abspath(os.path.dirname(__file__))
    with open(os.path.join(here, 'README.md'), encoding='utf-8') as f:
        return f.read()

# قراءة متطلبات المشروع
def read_requirements():
    here = os.path.abspath(os.path.dirname(__file__))
    with open(os.path.join(here, 'requirements.txt'), encoding='utf-8') as f:
        return [line.strip() for line in f if line.strip() and not line.startswith('#')]

setup(
    name="project-template-generator",
    version="1.0.0",
    author="Project Template Generator Team",
    author_email="admin@ptg.dev",
    description="أداة شاملة لإنشاء قوالب المشاريع الاحترافية لأكثر من 15 لغة وإطار عمل",
    long_description=read_long_description(),
    long_description_content_type="text/markdown",
    url="https://github.com/ptg/project-template-generator",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Code Generators",
        "Topic :: Software Development :: Libraries :: Application Frameworks",
        "Environment :: Console",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=22.0.0",
            "flake8>=5.0.0",
            "mypy>=0.991",
            "pre-commit>=2.20.0",
        ],
        "docs": [
            "sphinx>=5.0.0",
            "sphinx-rtd-theme>=1.0.0",
            "myst-parser>=0.18.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "ptg=main:main",
            "project-template-generator=main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["templates/**/*", "assets/**/*", "configs/**/*"],
    },
    zip_safe=False,
    keywords="project template generator framework cli development tools",
    project_urls={
        "Bug Reports": "https://github.com/ptg/project-template-generator/issues",
        "Source": "https://github.com/ptg/project-template-generator",
        "Documentation": "https://ptg-docs.readthedocs.io",
    },
)