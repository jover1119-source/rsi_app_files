import jsbsim

flight_dynamics_model = jsbsim.FGFDMExec(None)

flight_dynamics_model.set_aircraft_path("C:/Users/aover/AppData/Local/JSBSim/aircraft")

flight_dynamics_model.load_model("C:/Users/aover/AppData/Local/JSBSim/aircraft/kite")

flight_dynamics_model.load_script("C:/Users/aover/AppData/Local/JSBSim/scripts/kite_run.xml")

flight_dynamics_model.load_ic("C:/Users/aover/AppData/Local/JSBSim/aircraft/kite/reset00.xml", True)

flight_dynamics_model.run_ic()

while flight_dynamics_model.run():
    pass
