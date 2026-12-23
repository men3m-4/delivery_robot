# delivery_robot_description

URDF/Xacro description of the Delivery Robot: an enclosed indoor delivery robot with four compartments, two drive wheels and four swivel casters. The package contains the robot model, meshes, an RViz configuration and one launch file that opens Gazebo Harmonic and RViz2.

## Specifications

| Property | Value | Basis |
|---|---|---|
| Overall size (L x W x H) | 538 x 534 x 1052 mm | 
| Total mass | 60 kg | Published |
| Compartments | 4, each 187 x 410 x 280 mm (W x D x H) | 
| Door travel | 90 deg |
| Drive wheel diameter | 180 mm |
| Drive wheel track | 460 mm |
| Caster wheel diameter | 60 mm |

Published values come from the specification of the reference platform.

## Main components

| Link | Parent joint | Type |
|---|---|---|
| `base_link` | - | Root, on the ground at the centre of the footprint |
| `door_1_link` (upper left), `door_2_link` (upper right) | `door_1_joint`, `door_2_joint` | Revolute |
| `door_3_link` (lower left), `door_4_link` (lower right) | `door_3_joint`, `door_4_joint` | Revolute |
| `drive_left_wheel_link`, `drive_right_wheel_link` | `drive_*_wheel_joint` | Continuous |
| `front_left`, `front_right`, `rear_left`, `rear_right` `_caster_link` | `*_caster_joint` | Continuous |
| `front_left`, `front_right`, `rear_left`, `rear_right` `_wheel_link` | `*_wheel_joint` | Continuous |
| `display_link` | `display_joint` | Fixed |
| `lidar_link` | `lidar_joint` | Fixed |
| `camera_link`, `camera_lower_link`, `camera_top_link` | `camera*_joint` | Fixed |




## Directory structure

```text
delivery_robot_description/
├── launch/
│   └── display_gazebo.launch.py
├── meshes/
├── urdf/
│   ├── delivery_robot.urdf.xacro
│   ├── links.xacro
│   ├── joints.xacro
│   └── materials.xacro
├── rviz/
│   └── delivery_robot.rviz
├── CMakeLists.txt
├── package.xml
└── README.md
```

Meshes are binary STL files in metres, named `<component>_<material>.stl`.

## Dependencies

- ROS 2 Jazzy
- Gazebo Harmonic
- `joint_state_publisher_gui`, `robot_state_publisher`, `ros_gz_sim`, `rviz2`, `xacro`

## Build

From the workspace root:

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --packages-select delivery_robot_description
source install/setup.bash
```

## Launch

```bash
ros2 launch delivery_robot_description display_gazebo.launch.py
```

The joint sliders move the model in RViz2 only. Gazebo simulates the robot independently.
