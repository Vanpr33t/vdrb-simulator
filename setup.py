from setuptools import setup, find_packages

setup(
    name="dualrail-virtualized-qubit",
    version="0.1.0",
    author="Vanpreet Singh Sandhu",
    author_email="vanpreet.sandhu@urbego.in",
    description="A pedagogical exploration of Virtualized Dual-Rail Bits (VDRB) as an analogy for qubits in quantum computing.",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/DualRail-Virtualized-Qubit",
    packages=find_packages(include=["src", "src.*"]),
    install_requires=[
        "matplotlib>=3.8.0",
        "numpy>=1.24.0",
        "qiskit>=2.0.0",
        "qiskit-aer>=0.14.0",
        "pytest>=7.0",
    ],
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Education",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Topic :: Scientific/Engineering :: Physics",
        "Topic :: Education",
    ],
    python_requires=">=3.8",
)
