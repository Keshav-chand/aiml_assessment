from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="aimlassisgnment",
    version="0.1",
    author="Keshav",
    packages=find_packages(),
    install_requires = requirements,
)