from setuptools import setup, find_packages

setup(
    name='finance_tracker',
    version='0.0.2',
    packages=find_packages(),
    install_requires=[],
    scripts=['bin/finance_tracker'],
    author='Носикова Мария',
    author_email='masanosikova7@gmail.com',
    description='Пакет для учёта расходов и доходов',
    python_requires='>=3.7',
)
