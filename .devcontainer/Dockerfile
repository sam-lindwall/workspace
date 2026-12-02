FROM ros:jazzy

SHELL ["/bin/bash", "-o", "pipefail", "-c"]

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        ca-certificates \
        curl \
        git \
        gnupg \
        lsb-release \
        mesa-utils \
        python3-colcon-common-extensions \
        python3-rosdep \
        ros-jazzy-ros-gz \
        ros-jazzy-rviz2 \
        x11-apps \
    && mkdir -p /etc/apt/keyrings \
    && curl -fsSL https://packages.osrfoundation.org/gazebo.gpg \
        -o /etc/apt/keyrings/pkgs-osrf-archive-keyring.gpg \
    && . /etc/os-release \
    && echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/pkgs-osrf-archive-keyring.gpg] http://packages.osrfoundation.org/gazebo/ubuntu-stable $VERSION_CODENAME main" \
        > /etc/apt/sources.list.d/gazebo-stable.list \
    && apt-get update \
    && apt-get install -y --no-install-recommends gz-harmonic \
    && rosdep init || true \
    && rm -rf /var/lib/apt/lists/*
