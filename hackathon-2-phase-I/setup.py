from setuptools import setup, find_packages

setup(
    name="console_todo_app",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        # No external dependencies for this console application
        # Using only built-in Python libraries
    ],
    entry_points={
        'console_scripts': [
            'todo=src.cli.main:main',
        ],
    },
    author="AI Developer",
    description="A console-based todo application with in-memory storage",
    python_requires='>=3.13',
)