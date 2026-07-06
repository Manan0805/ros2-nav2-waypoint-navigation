import os
import launch
import launch_ros
from launch import LaunchDescription

from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.actions import IncludeLaunchDescription

def generate_launch_description():
    pkg_share=launch_ros.substitutions.FindPackageShare(package="roboai_project").find("roboai_project")
    default_model_path=os.path.join(pkg_share , "models/urdf/roboai_robot.xacro")
    default_rviz_config=os.path.join(pkg_share ,"config/rviz_config.rviz")
    
    state_publisher_launch_dir=os.path.join(pkg_share , "launch")
    rviz_launch_dir=os.path.join(pkg_share, "launch")

    state_publisher_launch_cmd= IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(state_publisher_launch_dir,"state_publisher_launch.py")

        )
    )

    rviz_launch_cmd=IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(rviz_launch_dir,"rviz_launch.py")
        )
    )
    return LaunchDescription([
        launch.actions.DeclareLaunchArgument(
            name="model",
            default_value=default_model_path,
            description="abs path to robo urdf"
        ),
        launch.actions.DeclareLaunchArgument(
            name="rviz",
            default_value=default_rviz_config,
            description="abs path to rviz config"
        ),
        state_publisher_launch_cmd,
        rviz_launch_cmd
        
    ])