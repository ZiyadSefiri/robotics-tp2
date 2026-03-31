import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, Command
from launch_ros.actions import Node

def generate_launch_description():

    # 1. Paths and Config
    pkg_description = get_package_share_directory('my_robot_description')
    
    # Allow choosing which file to load via launch argument
    # Default is the 3R arm xacro
    xacro_file_arg = DeclareLaunchArgument(
        'xacro_file',
        default_value='planar_arm_3r.xacro',
        description='Name of the xacro/urdf file in the urdf/ folder'
    )

    xacro_path = [os.path.join(pkg_description, 'urdf', LaunchConfiguration('xacro_file'))]

    # 2. Nodes
    
    # Robot State Publisher
    # Uses xacro command to process the file
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': Command(['xacro ', xacro_path])}]
    )

    # Joint State Publisher GUI
    joint_state_publisher_gui_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui'
    )

    # RViz2
    rviz_config_path = os.path.join(pkg_description, 'rviz', 'urdf_config.rviz')
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', rviz_config_path]
    )

    return LaunchDescription([
        xacro_file_arg,
        robot_state_publisher_node,
        joint_state_publisher_gui_node,
        rviz_node
    ])
