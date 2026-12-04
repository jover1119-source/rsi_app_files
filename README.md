# rsi_app_files
This is a repository with all the files I am including with my application to the Research Science Institute. It includes my fiber analysis program and my files for my JSBSim project.

anaylyze_json.py is the research project I completed. I use it by giving the file path of the .json image I want to process.

kite.xml, reset_00.xml, and kite_run.xml are all XML files that I run with JSBSim in Command Prompt. They configure a plane I created and allow me to test its flyability with a pre-planned flight within the simulator.

run_python_kite.py is how I can run my XML code file through Python instead of through JSBSim.

kite_environment.py is the environment for an ML agent created with the Gymnasium library. With this ML agent, I am rewarding flight stability in the roll direction to use this simulated plane as an energy kite.

training_kite.py is the actual training of the ML agent. It controls the timesteps and reward of the ML agent.

Thanks!
