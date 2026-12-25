import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import AppendEnvironmentVariable, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    package_share = get_package_share_directory('delivery_robot_description')
    ros_gz_sim_share = get_package_share_directory('ros_gz_sim')

    xacro_file = os.path.join(package_share, 'urdf', 'delivery_robot.urdf.xacro')
    sdf_file = os.path.join(package_share, 'urdf', 'delivery_robot_updated.sdf')
    world_file = os.path.join(package_share, 'urdf', 'delivery_world.sdf')
    bridge_config = os.path.join(package_share, 'urdf', 'delivery_bridge.yaml')
    rviz_config = os.path.join(package_share, 'rviz', 'delivery_robot.rviz')
    robot_description = ParameterValue(Command(['xacro ', xacro_file]), value_type=str)

    resource_path = AppendEnvironmentVariable(
        name='GZ_SIM_RESOURCE_PATH',
        value=os.path.dirname(package_share),
    )

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(ros_gz_sim_share, 'launch', 'gz_sim.launch.py')
        ),
        launch_arguments={'gz_args': f'-r "{world_file}"'}.items(),
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': robot_description, 'use_sim_time': True}],
        output='screen',
    )

    # Bridge actual simulated joint states, clock, sensors and commands.
    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        parameters=[{'config_file': bridge_config}],
        output='screen',
    )

    spawn_robot = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=['-world', 'empty', '-name', 'delivery_robot', '-file', sdf_file, '-z', '0.02'],
        output='screen',
    )

    rviz = Node(
        package='rviz2',
        executable='rviz2',
        arguments=['-d', rviz_config],
        parameters=[{'use_sim_time': True}],
        output='screen',
    )

    return LaunchDescription([
        resource_path,
        gazebo,
        robot_state_publisher,
        bridge,
        spawn_robot,
        rviz,
    ])
