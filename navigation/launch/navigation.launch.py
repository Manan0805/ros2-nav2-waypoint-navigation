import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():

    nav2_launch_dir = os.path.join(
        get_package_share_directory('nav2_bringup'),
        'launch'
    )

    use_sim_time = LaunchConfiguration('use_sim_time', default='True')

    map_dir = LaunchConfiguration(
        'map',
        default=os.path.join(
            get_package_share_directory('roboai_project'),
            'navigation',
            'maps',
            'map_002.yaml'
        )
    )

    param_file_name = 'nav2_params.yaml'

    param_dir = LaunchConfiguration(
        'params_file',
        default=os.path.join(
            get_package_share_directory('roboai_project'),
            'navigation',
            'config',
            param_file_name
        )
    )

    navigation_launch_cmd = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [nav2_launch_dir, '/bringup_launch.py']
        ),
        launch_arguments={
            'map': map_dir,
            'use_sim_time': use_sim_time,
            'params_file': param_dir
        }.items(),
    )

    rviz_launch_cmd = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=[
            '-d',
            os.path.join(
                get_package_share_directory('nav2_bringup'),
                'rviz',
                'nav2_default_view.rviz'
            )
        ],
        parameters=[{'use_sim_time': True}],
        output='screen'
    )

    return LaunchDescription([
        navigation_launch_cmd,
        rviz_launch_cmd
    ])