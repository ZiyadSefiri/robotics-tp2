# TP2: Robot Description (URDF & Xacro)

Modeling planar arms and a mobile robot for ROS 2.

## Theoretical Concepts

### 1. TF Tree and robot_state_publisher
The **TF Tree** is a hierarchical structure representing the spatial relationship between different frames (links) of the robot. 
- `robot_state_publisher` takes the URDF/Xacro description and the current joint positions (from `/joint_states`).
- It calculates the transformation (Rotation + Translation) between every parent and child link.
- It broadcasts these transformations to the `/tf` topic, allowing RViz to render the robot correctly.

### 2. Forward Kinematics (3R Arm)
Given link lengths $L_1, L_2, L_3$ and joint angles $q_1, q_2, q_3$:
- **Equation**: $x = L_1 \cos(q_1) + L_2 \cos(q_1 + q_2) + L_3 \cos(q_1 + q_2 + q_3)$
- **Calculation for $q_1=0, q_2=90^\circ, q_3=-90^\circ$**:
  - $L_1=0.5, L_2=0.4, L_3=0.2$
  - $x = 0.5 \cos(0) + 0.4 \cos(0+90^\circ) + 0.2 \cos(0+90^\circ-90^\circ)$
  - $x = 0.5(1) + 0.4(0) + 0.2(1) = \mathbf{0.7m}$

## Usage

1. **Build the package**:
   ```bash
   cd ~/ros2_ws
   colcon build --packages-select my_robot_description
   source install/setup.bash
   ```

2. **Visualize the models**:
   - **3R Arm**:
     ```bash
     ros2 launch my_robot_description display.launch.py xacro_file:=planar_arm_3r.xacro
     ```
   - **Mobile Robot**:
     ```bash
     ros2 launch my_robot_description display.launch.py xacro_file:=mobile_robot.xacro
     ```
   - **2R Arm (URDF)**:
     ```bash
     ros2 launch my_robot_description display.launch.py xacro_file:=planar_arm_2r.urdf
     ```
