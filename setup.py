from setuptools import setup, find_packages

setup(
    name='finance_tracker',
    version='1.0.0',
    packages=find_packages(),
    install_requires=[],
    scripts=['bin/finance_tracker'],
    author='Носикова Мария',
    author_email='masanosikova7@gmail.com',
    description='Пакет для учёта расходов и доходов',
    long_description=open('README.md', encoding='utf-8').read(),
    long_description_content_type='text/markdown',
    python_requires='>=3.7',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
)
