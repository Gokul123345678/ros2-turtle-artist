from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, Shutdown
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('shape', default_value='star',
                              description='star, square or letter_g'),
        Node(package='turtlesim', executable='turtlesim_node', on_exit=Shutdown()),
        Node(package='p02_turtle_controller', executable='shape_drawer', output='screen',
             parameters=[{'shape': LaunchConfiguration('shape')}]),
    ])
