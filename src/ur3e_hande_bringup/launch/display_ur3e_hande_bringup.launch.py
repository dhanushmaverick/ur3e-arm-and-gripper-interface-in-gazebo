import os
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription, AppendEnvironmentVariable
from ament_index_python.packages import get_package_share_directory
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
from launch.substitutions import LaunchConfiguration, Command, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare

set_gz_resource_path = AppendEnvironmentVariable(
        'GZ_SIM_RESOURCE_PATH',
        PathJoinSubstitution([FindPackageShare('ur3e_hande_bringup'), '..'])
    )

def generate_launch_description():

    # Path to combined xacro
    robot_description_content = Command([
        'xacro ',
        PathJoinSubstitution([
            FindPackageShare('ur3e_hande_bringup'),
            'urdf',
            'ur3e_hande_bringup.xacro'
        ])
    ])

    robot_description = {
        'robot_description': robot_description_content
    }

    # Robot state publisher
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name = 'robot_state_publisher',
        output='screen',
        parameters=[robot_description]
    )

    # Joint state publisher GUI (to move joints)
    joint_state_publisher_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        output='screen'
    )

    # RViz node
    rviz_node = Node(
        name = 'rviz2',
        package='rviz2',
        executable='rviz2',
        output='screen'
    )

    spawn_node = Node(package='ros_gz_sim',
        executable='create', 
        arguments=[
        '-name', 'ur3e_hande',
        '-x', '1',
        '-y', '1',
        '-z', '0',
        '-r', '0',
        '-p', '0',
        '-Y', '3.14',
        '-topic', '/robot_description'],
        output='screen'
        )
    gazebo_node = IncludeLaunchDescription( PythonLaunchDescriptionSource(
            [PathJoinSubstitution([FindPackageShare('ros_gz_sim'),
            'launch',
            'gz_sim.launch.py'])]),
            launch_arguments=[('gz_args', [' -r -v 4 empty.sdf'])]
        )
    
    return LaunchDescription([
        set_gz_resource_path,
        joint_state_publisher_node,
        robot_state_publisher_node,
        rviz_node,
        spawn_node,
        gazebo_node
    ])