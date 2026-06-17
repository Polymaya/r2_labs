from absl import app, flags

from r2_labs import client as r2client
from r2_labs import rpc_api

# Defining flags for Robot hostnames and trajectory period
FLAGS = flags.FLAGS
flags.DEFINE_float("period", 5.0, "Period of the trajectory")
flags.DEFINE_list(
    "hostnames",
    ["bronze", "diamond"],
    "Hostname of the robot running the RPC API service.",
)

def main(_):

  # Defining robot 1 - Bronze
  bronze = r2client.Robot(
      f"tcp://{FLAGS.hostnames[0]}:{rpc_api.DEFAULT_PORT}",
      query_server_address=f"tcp://{FLAGS.hostnames[0]}:{rpc_api.DEFAULT_QUERY_PORT}",
      training_server_address=f"tcp://{FLAGS.hostnames[0]}:{rpc_api.DEFAULT_MODEL_TRAINER_PORT}",
  )
  bronze.exec_mode.set_execution_mode(rpc_api.ExecutionMode.READY)

  # Defining robot 2 - Diamond
  diamond = r2client.Robot(
      f"tcp://{FLAGS.hostnames[1]}:{rpc_api.DEFAULT_PORT}",
      query_server_address=f"tcp://{FLAGS.hostnames[1]}:{rpc_api.DEFAULT_QUERY_PORT}",
      training_server_address=f"tcp://{FLAGS.hostnames[1]}:{rpc_api.DEFAULT_MODEL_TRAINER_PORT}",
  )
  diamond.exec_mode.set_execution_mode(rpc_api.ExecutionMode.READY)

  # ----- Action block -----
  # Do the thing
  motion_future = bronze.behaviour.visual_trajectory_motion(
      visual_trajectory_name="test_down",
  )

  # Wait for it to finish
  print("Moving ...")
  motion_future.result()
  # -----------------------

  # ----- Action block -----
  # Do the thing
  motion_future = bronze.behaviour.visual_trajectory_motion(
      visual_trajectory_name="open_pick_up",
  )

  # Wait for it to finish
  print("Closing")
  motion_future.result()
  # -----------------------

  # ----- Action block -----
  # Do the thing
  motion_future = bronze.behaviour.trajectory_motion(
      trajectory_name="move left",
  )

  # Wait for it to finish
  print("Moving left")
  motion_future.result()
  # -----------------------
    

if __name__ == "__main__":
  app.run(main)
