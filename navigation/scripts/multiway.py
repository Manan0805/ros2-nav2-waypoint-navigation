#! /usr/bin/env python3
# Copyright 2021 Samsung Research America
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import rclpy


"""
Basic navigation demo to go to pose.
"""


def main():
    rclpy.init()

    navigator = BasicNavigator()
    initial_pose = PoseStamped()
    initial_pose.header.frame_id = 'map'
    initial_pose.header.stamp = navigator.get_clock().now().to_msg()
    initial_pose.pose.position.x = 0.0097
    initial_pose.pose.position.y = -0.0024
    initial_pose.pose.orientation.z = 0.0
    initial_pose.pose.orientation.w = 1.0
    navigator.setInitialPose(initial_pose)

    navigator.waitUntilNav2Active()
    locations = {
    "canteen": (7.14, 7.241, -0.01, 0.99),
    "library": (-8.943, -3.685, 0.70, 0.71),
    "mechanical": (-5.27, 7.27, -0.25, 0.97)
    }
    while True:
        route=[]
        valid_route=True
        destination =input("Campus Delivery Bot\n Destinations Available\nCanteen\nLibrary\nMechanical\nEnter the route you want to take").lower()
        destination_list=destination.split(",")
        for destination in destination_list:

            if destination not in locations:
                print(f"Invalid Route\n{destination} not found\nENTER NEW ROUTE!!!")
                valid_route=False
        if valid_route==False:
            continue

        for destination in destination_list:
            x,y,z,w=locations[destination]
            goal_pose = PoseStamped()
            goal_pose.header.frame_id = 'map'
            goal_pose.header.stamp = navigator.get_clock().now().to_msg()
            goal_pose.pose.position.x =x
            goal_pose.pose.position.y =y
            goal_pose.pose.orientation.z = z
            goal_pose.pose.orientation.w = w
            route.append(goal_pose)
        navigator.followWaypoints(route)

        while not navigator.isTaskComplete():
            pass
        result = navigator.getResult()
        if result == TaskResult.SUCCEEDED:
            print('Goal succeeded!') 
            question=input("What would you like to do?\nNew Destination \nExit").lower()
            if question=='exit' or question=='e':
                break
            elif question=='new destination':
                continue
            else:
                break
        elif result == TaskResult.CANCELED:
            print('Goal was canceled!')
        elif result == TaskResult.FAILED:
            print('Goal failed!')
        else:
            print('Goal has an invalid return status!')

    navigator.lifecycleShutdown()

    exit(0)


if __name__ == '__main__':
    main()