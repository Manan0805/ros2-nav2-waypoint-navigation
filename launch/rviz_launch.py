import os
import launch
import launch_ros
from launch_ros.descriptions import ParameterValue
from launch.substitutions import LaunchConfiguration,Command
from launch_ros.actions import Node
def generate_launch_description():
    pkg_share=launch_ros.substitutions.FindPackageShare(package="roboai_project").find("roboai_project")
    default_rviz_config=os.path.join(pkg_share,'config/rviz_config.rviz')
    use_sim_time=LaunchConfiguration('use_sim_time')
   
    return launch.LaunchDescription([
        launch.actions.DeclareLaunchArgument(
            name='use_sim_time',
            default_value='False',
            description='flag to represent simulation sim time'
        ),
         launch.actions.DeclareLaunchArgument(
            name='default_rviz_config',
            default_value=default_rviz_config,
            description='Absolute path to rviz config'
        ),
        Node(
            package="rviz2",
            executable="rviz2",
            name="rviz2",
            output="screen",
            parameters=[{'use_sim_time':use_sim_time}],
            arguments=["-d",LaunchConfiguration('default_rviz_config')]
        )
    

])