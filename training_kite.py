from kite_environment import KiteEnvironment
from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import CheckpointCallback

environment = KiteEnvironment()

model = PPO(
    'MlpPolicy',
    environment,
    verbose = 1,
    learning_rate = 0.0003,
    n_steps = 4096,
    batch_size = 64,
    n_epochs = 10,
    tensorboard_log='./kite_tensorboard/'
)

print("Training starting!")
model.learn(total_timesteps=50000)
model.save("kite_ml_agent")
print("Training completed and model saved!")

observation, _ = environment.reset()
total_reward = 0

for i in range(9000):
    action, _ = model.predict(observation, deterministic=True)
    observation, reward, crashed, ended, _ = environment.step(action)
    total_reward += reward
    if crashed or ended:
        break

checkpoint_callback = CheckpointCallback(
    save_freq=50000,
    save_path='./kite_checkpoints/',
    name_prefix='kite_model'
)

model.learn(
    total_timesteps=2000000,
    callback=checkpoint_callback
)

print(f"Training session complete; total reward = {total_reward}.")
environment.close()