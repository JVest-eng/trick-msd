#include "../include/MassSpringDamper.hh"

#include "trick/integrator_c_intf.h"
#include <cstddef>

int MassSpringDamper::DefaultData(void) {
    Mass = 1.0;
    Stiffness = 25.0;
    Damping = 1.0;

    Position = 1.0;
    Velocity = 0.0;
    Acceleration = 0.0;

    Disturbance = 0.0;
    ControllerForce = 0.0;
    
    return 0; //success value, true when low
}

int MassSpringDamper::Derivatives(void) {
    //take mx'' + bx' + kx = delta + u
    Acceleration = (Disturbance + ControllerForce - Damping * Velocity - Stiffness * Position) / Mass;
    return 0; //success value, true when low
}

int MassSpringDamper::Propagate(void) {
    int iPass;
    load_state(&Position, &Velocity, NULL); //state vectors
    load_deriv(&Velocity, &Acceleration, NULL); //derivative of state vectors
    iPass = integrate(); //1 integration pass

    unload_state(&Position, &Velocity, NULL);  //unpack vectors into known sim addresses.

    return iPass; //zero means integration complete
}