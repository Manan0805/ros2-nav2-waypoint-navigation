# ROS2 Autonomous Waypoint Navigation using Nav2 Commander API

A ROS2 Humble project demonstrating autonomous waypoint navigation using the Nav2 Simple Commander API. The robot accepts user-defined destinations through the terminal, validates the mission, generates navigation goals, and autonomously follows multiple waypoints inside a simulated environment.

This project was developed to gain hands-on experience with the Nav2 navigation stack, waypoint-based mission execution, and ROS2 Commander API before moving on to custom ROS2 Actions and higher-level mission management.

---

## Features

- Autonomous navigation using Nav2
- Single-goal navigation
- Multi-waypoint navigation
- Interactive terminal-based mission planning
- Waypoint validation
- Real-time mission execution
- PoseStamped waypoint generation
- Navigation feedback monitoring
- ROS2 Humble compatible

---

## Tech Stack

- ROS2 Humble
- Nav2
- Python
- Gazebo Classic
- RViz2

---

## Project Workflow

```text
User Input
     │
     ▼
Destination Validation
     │
     ▼
Generate PoseStamped Goals
     │
     ▼
followWaypoints()
     │
     ▼
Nav2 Navigation Stack
     │
     ▼
Autonomous Robot Navigation
```

---

## Current Capabilities

- Navigate to a single destination
- Navigate through multiple destinations
- Execute waypoint missions using Nav2 Commander API
- Validate user-entered destinations
- Track navigation progress
- Return mission status (Succeeded / Failed / Cancelled)

---

## Example

```text
Campus Delivery Mission

Available Destinations

canteen
library
mechanical

Enter Route:

canteen,library,mechanical
```

Robot executes

```text
Start

↓

Canteen

↓

Library

↓

Mechanical
```

---

## Repository Structure

```
ros2-nav2-waypoint-navigation/

├── launch/
├── navigation/
│   ├── scripts/
│   └── launch/
├── config/
├── maps/
├── models/
├── package.xml
├── CMakeLists.txt
└── README.md
```

---

## Installation

Clone the repository

```bash
cd ~/your_ws/src

git clone <repository-url>
```

Build

```bash
cd ..

colcon build --symlink-install
```

Source

```bash
source install/setup.bash
```

---

## Running

Launch Gazebo

```bash
ros2 launch <your_package> <simulation_launch>.launch.py
```

Launch Navigation

```bash
ros2 launch <your_package> <navigation_launch>.launch.py
```

Run the waypoint navigator

```bash
ros2 run <your_package> multiway.py
```

---

## Future Improvements

- Delivery Manager Node
- Pickup → Drop Mission Planner
- Custom ROS2 Action Server
- Dynamic waypoint generation
- QR-based delivery confirmation
- Battery-aware navigation
- Web dashboard
- Voice commands
- Fleet management support

---

## Learning Outcomes

Through this project I gained practical experience with:

- ROS2 Node Development
- Nav2 Simple Commander API
- PoseStamped
- Waypoint Navigation
- followWaypoints()
- Navigation Feedback
- Mission Planning
- Robot Navigation Debugging

---

## Demo

Demo video:

https://www.linkedin.com/posts/manan-gokani-3583a1184_ros2-nav2-robotics-ugcPost-7479901722677731328-Fb6C/?utm_source=social_share_send&utm_medium=member_desktop_web&rcm=ACoAACt71rQBRrnNB84bIO3_aTpRns03tayuHvs

---

## Author

**Manan Gokani**

Mechanical Engineering (Robotics Honors)

ROS2 • Robotics • Autonomous Navigation