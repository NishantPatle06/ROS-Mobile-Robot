# ROS 2 Autonomous Mobile Robot Simulation

This is a complete ROS 2 package containing a differential-drive mobile robot simulated in Gazebo. It features LiDAR-based obstacle avoidance and camera-based visual perception using OpenCV.

This project was built to demonstrate proficiency in **Control Systems, Robotics, and Computer Vision** for the Morphle Labs internship application.

## Features
- **URDF / Xacro:** Full robot model with physics, collision, and visual properties.
- **Gazebo Plugins:** Differential drive controller, LiDAR ray sensor, and Camera sensor.
- **Obstacle Avoidance Node:** A Python node that subscribes to `/scan` and publishes to `/cmd_vel` to autonomously navigate around walls.
- **Vision Node:** A Python node that subscribes to `/camera/image_raw`, processes the feed using OpenCV (Canny Edge Detection), and displays the result.

---

## How to run this on "The Construct" (Web Browser)

Since you are on a Mac, the absolute easiest way to run this without installing Ubuntu or Virtual Machines is by using **The Construct (ROSDS)** cloud environment.

### Step 1: Create a Project
1. Go to [app.theconstructsim.com](https://app.theconstructsim.com) and create a free account.
2. Go to **My Rosjects** and click **Create a New Rosject**.
3. Select **ROS 2 Humble** as the ROS distribution.

### Step 2: Upload the Code
1. Open the project. You will see a web IDE and a terminal.
2. In the terminal, navigate to the source folder:
   ```bash
   cd ~/ros2_ws/src
   ```
3. Upload or drag-and-drop this entire `mobile_robot_sim` folder into the `~/ros2_ws/src` directory.

### Step 3: Build and Run
1. Build the package:
   ```bash
   cd ~/ros2_ws
   colcon build --packages-select mobile_robot_sim
   source install/setup.bash
   ```
2. Launch the simulation:
   ```bash
   ros2 launch mobile_robot_sim sim.launch.py
   ```
3. Click the **Gazebo icon** on the left sidebar to open the 3D graphical simulation window! 
4. The robot will start moving autonomously, and you can see the OpenCV vision windows if you open the graphical tools.

---

## Author
Nishant Patle
