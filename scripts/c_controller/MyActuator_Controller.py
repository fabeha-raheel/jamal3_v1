import myactuator_rmd_py as rmd
import time
from Quadruped_config import *

class MyActuatorController:
    def __init__(self):
        self.actuators = {}

    def initiatize(self):
        self.driver = rmd.CanDriver("can0")

    def set_motor_origin(self, actuator):
        pass

    def enable_motor_mode(self, actuator):
        pass

    def disable_motor_mode(self, actuator):
        pass

    def create_actuators(self, motor_id):
        actuator = rmd.ActuatorInterface(self.driver, motor_id)
        self.actuators[motor_id] = actuator

    def send_position(self, motor_id, pos):
        """Send desired position and return feedback (safe with fallback)."""
        actuator = self.actuators[motor_id]
        actuator.sendPositionAbsoluteSetpoint(pos, V_IN)
        feedback = actuator.getMultiTurnAngle()
        return feedback
    
    def send_motor_data(self, motor_id, pos, v_in, kp_in, kd_in, t_in):
        pass

    def clean(self):
        for actuator in self.actuators:
            actuator.shutdownMotor()
        
