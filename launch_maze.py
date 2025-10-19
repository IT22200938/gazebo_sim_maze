#!/usr/bin/env python3
"""
Launch file for TurtleBot3 Maze World in Gazebo Sim
Phase 01: Maze World Generation Only
"""

import os
from launch import LaunchDescription
from launch.actions import ExecuteProcess, DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    # Get the current directory
    pkg_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Path to the world file
    world_file = os.path.join(pkg_dir, 'turtlebot3_maze.sdf')
    
    # Declare launch arguments
    use_sim_time = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true',
        description='Use simulation time'
    )
    
    # Launch Gazebo with the maze world
    gazebo = ExecuteProcess(
        cmd=['gz', 'sim', world_file, '-r'],
        output='screen'
    )
    
    return LaunchDescription([
        use_sim_time,
        gazebo
    ])

