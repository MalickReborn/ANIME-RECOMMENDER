from setuptools import setup, find_packages

with open("requirements.txt", "r", encoding="utf-8") as f:
    requirements = f.read().splitlines()

setup(
    name= "LLMOPS-ANIME-RECOMMMENDER",
    version = "0.1",
    author = "Malick GUESSENND",
    packages = find_packages(),
    install_requires= requirements
)