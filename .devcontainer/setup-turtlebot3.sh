#!/usr/bin/env bash
set -eo pipefail

source /opt/ros/jazzy/setup.bash
set -u
mkdir -p /workspace/src

clone_if_missing() {
  local repository=$1
  local directory=$2
  if [[ ! -d "/workspace/src/$directory/.git" ]]; then
    git clone --branch jazzy --depth 1 "$repository" "/workspace/src/$directory"
  fi
}

clone_if_missing https://github.com/ROBOTIS-GIT/DynamixelSDK.git DynamixelSDK
clone_if_missing https://github.com/ROBOTIS-GIT/turtlebot3_msgs.git turtlebot3_msgs
clone_if_missing https://github.com/ROBOTIS-GIT/turtlebot3.git turtlebot3
clone_if_missing https://github.com/ROBOTIS-GIT/turtlebot3_simulations.git turtlebot3_simulations

apt-get update
rosdep update
rosdep install \
  --from-paths \
    /workspace/src/turtlebot3/turtlebot3_description \
    /workspace/src/turtlebot3/turtlebot3_teleop \
    /workspace/src/turtlebot3_simulations/turtlebot3_gazebo \
  --ignore-src --rosdistro jazzy -r -y
cd /workspace
colcon build --symlink-install \
  --packages-select turtlebot3_description turtlebot3_teleop turtlebot3_gazebo
