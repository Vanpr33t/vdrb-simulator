\# Virtualized Dual-Rail Bit (VDRB)



This repository contains code and research material for exploring the \*\*Virtualized Dual-Rail Bit (VDRB)\*\* — a pedagogical model that illustrates how carrying both a bit and its complement can act as a conceptual bridge toward understanding quantum superposition.



---



\## Overview

\- \*\*Dual-Rail Concept:\*\* Classical duplication of a bit and its complement, represented as `(b, ¬b)`.

\- \*\*VDRB:\*\* A "virtualized" form of dual-rail logic that helps learners grasp the idea of "holding 0 and 1 together".

\- \*\*Comparison with Qubits:\*\* Highlights similarities (two rails vs two states) and critical differences (no amplitudes, no interference, no entanglement).

\- \*\*Educational Value:\*\* Serves as a teaching tool for students, researchers, and technologists who want to understand the boundary between classical and quantum computing.



---



\## Repository Structure

```text

vdrb-simulator/

│

├── src/                        # Main source code

│   ├── \_\_init\_\_.py

│   ├── vdrb.py                  # Core VDRB class

│   ├── visualize.py             # Visualization functions

│   └── quantum\_compare.py       # (Optional) Qiskit comparison

│

├── examples/                   # Example scripts

│   └── demo.py

│   ├── demo2.py

│   └── demo\_compare.py

│

├── tests/                      # Unit tests

│   └── test\_vdrb.py

│   ├── test\_visualize.py

│   └── test\_quantum\_compare.py

│

├── docs/                       # Research paper

│   └── DualRail\_Virtualized\_Qubit.pdf

│

├── .gitignore

├── LICENSE

├── README.md                   # Main repo description

├── requirements.txt

└── setup.py                    # (Optional) for packaging



---



\## Getting Started

\### Prerequisites

\- Python 3.9+

\- (Optional) Jupyter Notebook


\### Installation

Clone the repository:

git clone https://github.com/your-username/vdrb-simulator.git

cd vdrb-simulator



Install dependencies:

pip install -r requirements.txt



---



\### Usage

Run a simple demo: 
python examples/demo.py
python examples/demo2.py
python examples/demo_compare.py

Or run unit tests: 
pytest tests/



---



\### Features

1. Represent classical bits as dual-rail pairs (b, ¬b)

2\. Propagate both rails simultaneously

3\. Compare behavior against quantum qubits

4\. Educational examples: Hadamard analogy, entanglement vs. independence, interference vs. deterministic duplication



---



\### Research Paper

The detailed explanation of this model is available in the preprint: [https://zenodo.org/records/17009844](https://zenodo.org/records/17009844)



---



\### Roadmap

1. Add visualization tools for VDRB circuits

2\. Expand Jupyter notebook examples

3\. Compare scaling behavior with qubits in simulation

4\. Publish educational slides and teaching resources



---



\### Contributing

Contributions are welcome.

Fork this repository, open an issue, or submit a pull request.



---



\### License

This project is licensed under the MIT License - see the LICENSE file for details.



---



\### Author

Vanpreet Singh Sandhu

Director of Operations, Urbego Services India Private Limited

ORCID: [0009-0007-1827-3567](https://orcid.org/0009-0007-1827-3567)

