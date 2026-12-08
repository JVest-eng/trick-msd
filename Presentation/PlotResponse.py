import numpy as np
import pandas as pd

import matplotlib
matplotlib.use("TkAgg")

import matplotlib.pyplot as plt

from pathlib import Path

ProjectRoot = Path(__file__).resolve().parent.parent

Data = pd.read_csv(
    ProjectRoot / "RUN_test/log_plant.csv"
)

Time = Data.iloc[:, 0].to_numpy()
Position = Data.iloc[:, 1].to_numpy()
Velocity = Data.iloc[:, 2].to_numpy()
Acceleration = Data.iloc[:, 3].to_numpy()

# Analytical model parameters
Mass = 1.0
Stiffness = 25.0
Damping = 1.0

InitialPosition = Position[0]
InitialVelocity = Velocity[0]

Alpha = Damping / (2 * Mass)
OmegaN = np.sqrt(Stiffness / Mass)
OmegaD = np.sqrt(OmegaN**2 - Alpha**2)

# Analytical underdamped response
PositionExact = np.exp(-Alpha * Time) * (
    InitialPosition * np.cos(OmegaD * Time)
    + (InitialVelocity + Alpha * InitialPosition)
    / OmegaD * np.sin(OmegaD * Time)
)

Error = Position - PositionExact

# Numerical verification
MaxError = np.max(np.abs(Error))
RMSE = np.sqrt(np.mean(Error**2))

print(f"Maximum absolute error: {MaxError:.8e} m")
print(f"RMSE: {RMSE:.8e} m")

# Visualization
Figure, Axes = plt.subplots(3, 1, sharex=True)

Axes[0].plot(Time, Position, label="Trick RK4")
Axes[0].plot(
    Time, PositionExact, "--", label="Analytical"
)
Axes[0].set_ylabel("Position (m)")
Axes[0].legend()

Axes[1].plot(Time, Velocity)
Axes[1].set_ylabel("Velocity (m/s)")

Axes[2].plot(Time, Error)
Axes[2].set_ylabel("Error (m)")
Axes[2].set_xlabel("Time (s)")

for Axis in Axes:
    Axis.grid(True)

Figure.tight_layout()
plt.show()