# Mass-Spring-Damper Simulation

A modular dynamical system simulation developed using NASA Trick, C++, and Python, with the long-term objective of demonstrating embedded feedback control and hardware-in-the-loop simulation.

## Objectives

- Implement physical dynamics in C++.
- Utilize NASA Trick's executive scheduler and numerical integration services.
- Verify numerical solutions against analytical references.
- Implement multirate data recording and telemetry.
- Develop a decoupled Python presentation layer.
- Integrate embedded control algorithms using a Digilent Zybo Z7-20.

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
- [x] Implement multirate data recording.
- [ ] Verify numerical accuracy.
- [ ] Implement Python visualization.
- [ ] Establish live Variable Server communication.
- [ ] Implement active vibration suppression.
- [ ] Integrate Zybo Z7-20 embedded controller.
- [ ] Evaluate hardware-in-the-loop performance.