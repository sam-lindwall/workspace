from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        # Settings you can override from the command line
        DeclareLaunchArgument('speed', default_value='0.15'),
        DeclareLaunchArgument('distance', default_value='0.4'),

        Node(
            package='autobots_nav',
            executable='drive_distance',
            name='drive_distance',
            output='screen',      # show the node's log messages in this terminal
            parameters=[{
                'speed': LaunchConfiguration('speed'),
                'distance': LaunchConfiguration('distance'),
            }],
        ),
    ])