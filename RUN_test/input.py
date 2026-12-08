# Physical parameters
dyn.plant.Mass = 1.0
dyn.plant.Stiffness = 25.0
dyn.plant.Damping = 1.0

# Initial conditions
dyn.plant.Position = 1.0
dyn.plant.Velocity = 0.0

# External forces
dyn.plant.Disturbance = 0.0
dyn.plant.ControllerForce = 0.0


# Data recording
exec(open("ModifiedData/mass_spring_damper.dr").read())
exec(open("ModifiedData/realtime.py").read()) #stub

#termination time
trick.stop(10.0)