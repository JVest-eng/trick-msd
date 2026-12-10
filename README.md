# Mass-Spring-Damper Simulation
*DISCLAIMER: Some supporting materials like documents or visualization tools were at least partly maintained by LLMs*
*Architecture, data visualization, and writing were developed by Jayden Nwalupue-Vester*

A modular dynamical system simulation developed using the TRICK simulation framework, C++, and Python, with the long-term objective of demonstrating embedded feedback control and hardware-in-the-loop simulation.

## Objectives

- Implement physical dynamics in C++.
- Utilize NASA Trick's executive scheduler and numerical integration services.
- Implement data recording.
- Develop a decoupled Python presentation layer.
- Integrate embedded control algorithms: This Project uses a Zybo Z7-20.

## Current capabilities

- Single-degree-of-freedom mass-spring-damper model.
- Fourth-order Runge-Kutta numerical integration at 1 kHz.
- Independently configurable data recording groups.
- External disturbance and control force inputs.
- Configurable initial conditions and physical parameters.

## Dependencies

- Ubuntu / WSL2
- NASA Trick Simulation Environment
- C++ compiler
- Python 3
- NumPy, Pandas and Matplotlib

## Building

With NASA Trick installed and configured:

```bash
trick-cp
```

Execute the generated `S_main` executable with `RUN_test/input.py`.

## Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Development roadmap

- [x] Implement physical model.
- [x] Configure Trick numerical integration.
- [x] Implement data recording.
- [ ] Implement Python visualization.
- [ ] Establish live Variable Server communication.
- [ ] Integrate embedded controller support.
- [ ] Evaluate hardware-in-the-loop performance.