# Autobots: ROS 2 Navigation in Simulation

Fall 2026 work for the **Autobots** research group at Georgia Tech, on the sub-team studying **robot navigation in dynamic environments**.

The goal for this semester was to learn ROS 2 and its navigation tools (Gazebo, Nav2, RViz, SLAM Toolbox) in simulation. Next semester, this work will move to the lab robot (IT 07) for navigation experiments with real sensors.

## Stack

| Component | Version |
|---|---|
| ROS 2 | Jazzy |
| Simulator | Gazebo Harmonic (`gz sim` 8) |
| Robot | TurtleBot3 Burger (simulated) |
| Navigation | Nav2 |
| Host | Apple Silicon Mac (M1), Docker dev container |

## What's in this repo

| Path | Description |
|---|---|
| `src/autobots_nav/` | [One line: e.g., node that publishes a timed velocity command on `/cmd_vel`, then stops] |
| `src/autobots_nav/` | [One line: e.g., node that subscribes to `/odom` or `/scan` and logs feedback] |
| `docs/` | Startup guide and troubleshooting notes for the container |

## Milestones this semester

- [x] Docker environment with ROS 2 Jazzy and Gazebo Harmonic running on Apple Silicon
- [x] Simulated TurtleBot3 driven with keyboard teleop
- [x] Traced command and sensor data flow with `ros2 topic info` / `ros2 topic echo`
- [x] Wrote my own ROS 2 Python nodes and packages
- [x] Autonomous navigation with Nav2 in a known map (goals sent from RViz, global planner)
- [ ] Build my own map with SLAM Toolbox and localize in it after a restart
- [ ] Handle obstacles that aren't on the map (local planner and costmaps)
- [ ] Script an A → B → A route through Nav2's action interface
- [ ] Deploy to the lab robot IT 07

## Running Gazebo on Apple Silicon

Gazebo Harmonic needs OpenGL 3.3 or newer. XQuartz on an M1 Mac only supports OpenGL 2.1, so Gazebo crashes on launch (the lidar sensor also needs OpenGL, so even the headless server crashes). The fix is to give the container its own virtual display and render on the CPU:

- **Xtigervnc** provides a virtual X display (`:1`) inside the container
- **Mesa llvmpipe** renders OpenGL 4.x in software (`LIBGL_ALWAYS_SOFTWARE=1`)
- **noVNC/websockify** shows that display in the Mac's browser at `http://localhost:6080/vnc.html`

```bash
# once per container start
nohup Xtigervnc :1 -geometry 1600x1000 -rfbport 5901 -interface 127.0.0.1 -SecurityTypes None > /tmp/xvnc.log 2>&1 &
DISPLAY=:1 nohup openbox > /tmp/openbox.log 2>&1 &
websockify -D --web=/usr/share/novnc/ 6080 127.0.0.1:5901
```

Required packages: `mesa-utils tigervnc-standalone-server openbox novnc websockify`

## Quick start

```bash
cd /workspace
colcon build --symlink-install
source /opt/ros/jazzy/setup.bash
source install/setup.bash
export DISPLAY=:1 LIBGL_ALWAYS_SOFTWARE=1 TURTLEBOT3_MODEL=burger

# Terminal 1: simulation
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py

# Terminal 2: teleop
ros2 run turtlebot3_teleop teleop_keyboard

# Nav2 with a known map
# [paste the launch command you used]
```

## Demo

[Screenshot or GIF of the robot reaching a Nav2 goal in RViz/Gazebo]
