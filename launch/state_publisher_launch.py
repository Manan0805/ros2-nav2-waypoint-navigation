import os
import launch
import launch_ros
from launch_ros.descriptions import ParameterValue
from launch.substitutions import LaunchConfiguration,Command
from launch_ros.actions import Node

def generate_launch_description():
    pkg_share=launch_ros.substitutions.FindPackageShare(package='roboai_project').find('roboai_project')
    default_model_path=os.path.join(pkg_share,'models/urdf/roboai_robot.xacro')
    use_sim_time=LaunchConfiguration('use_sim_time')

    robot_state_publisher_node=launch_ros.actions.Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[
            {'use_sim_time':use_sim_time},
            {'robot_description': ParameterValue(
                Command(
                    ['xacro ',LaunchConfiguration('model')]
                ),
                value_type=str
            )}]
    )
    joint_state_publisher_node = launch_ros.actions.Node(
    package='joint_state_publisher',
    executable='joint_state_publisher',
    name='joint_state_publisher',
    parameters=[
        {'use_sim_time': use_sim_time},
        
    ]
    )
    

    

    return launch.LaunchDescription([
        launch.actions.DeclareLaunchArgument(
            name='use_sim_time',
            default_value='True',
            description='flag to represent simulation sim time'
        ),
        launch.actions.DeclareLaunchArgument(
            name='model',
            default_value=default_model_path,
            description='Absolute path for robot urdf'
        ),
        robot_state_publisher_node,
        joint_state_publisher_node
    
    ])