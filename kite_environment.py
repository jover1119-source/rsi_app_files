import gymnasium as gym
from gymnasium import spaces
import os
import jsbsim
import numpy as np

class KiteEnvironment(gym.Env):
    def __init__(self):
        super().__init__()

        self.sim = jsbsim.FGFDMExec("C:/Users/aover/AppData/Local/JSBSim")
        self.sim.load_model("kite")
        self.dt = 0.00833333
        self.sim.set_dt(self.dt)
        self.max_steps = 57600
        self.step_count = 0

        self.action_space = spaces.Box(low=-1.0, high=1.0, shape=(4,), dtype=np.float32) # aileron (roll) control

        self.observation_space = spaces.Box(   # p-rad_sec (roll rate), q-rad_sec (pitch rate), alpha-deg (angle of attack), phi-deg (roll angle), theta-deg (pitch angle), h-agl-ft (altitude), vc-kts (airspeed)
            low = np.array([-360, -360, -180, -180, -90, 0, 0]),
            high = np.array([360, 360, 180, 180, 90, 10000, 150]),
            dtype=np.float32
        )

    def observation(self):
        return np.array([
            self.sim["velocities/p-rad_sec"] * 57.2958,
            self.sim["velocities/q-rad_sec"] * 57.2958,
            self.sim["aero/alpha-deg"],
            self.sim["attitude/phi-deg"],
            self.sim["attitude/theta-deg"],
            self.sim["position/h-agl-ft"],
            self.sim["velocities/vc-kts"]
        ])

    def reward(self):
        alt = self.sim["position/h-agl-ft"] # ft
        airspeed = self.sim["velocities/vc-kts"] * 0.514444 # m/s
        roll = self.sim["attitude/phi-deg"] # deg

        power = airspeed ** 3

        if alt < 100:
            power -= (100 - alt) * 0.1

        if roll > 50:
            power -= (roll - 50) * 0.1

        return power

    def reset(self, seed = None):
        super().reset(seed=seed)

        self.sim.load_ic("reset00", True)
        self.sim.run_ic()
        self.step_count = 0

        self.sim['fcs/throttle-cmd-norm'] = 0.05
        self.sim['fcs/aileron-cmd-norm'] = 0.0

        return self.observation(), {}

    def step(self, action):
        aileron = float(np.clip(action[0], -1.0, 1.0))
        self.sim['fcs/aileron-cmd-norm'] = aileron
        self.sim.run()
        self.step_count += 1

        reward = self.reward()
        observation = self.observation()
        altitude = self.sim["position/h-agl-ft"]
        crashed = bool(altitude < 5)
        ended = bool(self.step_count >= self.max_steps)

        return observation, reward, crashed, ended, {}

    def close(self):
        del self.sim


    