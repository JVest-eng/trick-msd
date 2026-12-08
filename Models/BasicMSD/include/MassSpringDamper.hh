/************************TRICK HEADER*************************
PURPOSE:
    (Mass Spring Damper Model)

LIBRARY DEPENDENCY:
    (
        (BasicMSD/src/MassSpringDamper.cpp)
    )
*************************************************************/

#ifndef __KUSER_MASS_SPRING_DAMPER_BASIC_HH //similar to pragma once
#define __KUSER_MASS_SPRING_DAMPER_BASIC_HH

class MassSpringDamper
{
    public:
        //physical parameters
        double Mass; /* kg Mass */
        double Damping; /* kg/s Damping coefficient */
        double Stiffness; /* kg/s2 Stiffness */

        //physics states
        double Position; /* m Displacement*/
        double Velocity; /* m/s Velocity */
        double Acceleration; /* m/s2 acceleration*/

        //external inputs
        double Disturbance; /* kg*m/s2 External Disturbance */
        double ControllerForce; /* kg*m/s2 Controller Input Force */

        //sim jobs
        int DefaultData();
        int Derivatives();
        int Propagate();
};

#endif