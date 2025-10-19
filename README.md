# TurtleBot3 Gazebo Maze Simulation

## Phase 01: Maze World Generation ✅

This phase includes the custom maze environment for ROS 2 Jazzy with TurtleBot3 Burger.

### 📁 Files Generated

- `turtlebot3_maze.sdf` - Complete Gazebo Sim world file with custom maze layout

### 🧱 Maze Specifications

- **Grid Size**: 6×6 cells
- **Cell Dimensions**: 0.5m × 0.5m (standard TurtleBot3 scale)
- **Total Maze Size**: 3.0m × 3.0m
- **Wall Dimensions**: 
  - Thickness: 0.05m
  - Height: 0.25m
- **Maze Layout**: Based on the reference image with bold lines as walls

### 🚀 How to Launch

#### Option 1: Direct Gazebo Launch
```bash
gz sim turtlebot3_maze.sdf
```

#### Option 2: With ROS 2 (recommended)
```bash
ros2 launch gazebo_ros gazebo.launch.py world:=turtlebot3_maze.sdf
```

### 📐 Coordinate System

- **Origin**: Center of the maze (0, 0, 0)
- **X-axis range**: -1.5m to +1.5m
- **Y-axis range**: -1.5m to +1.5m
- **Z-axis**: Ground at 0, walls extend to 0.25m

### 🎯 Maze Features

- Complete outer boundary walls
- Interior walls matching the reference maze pattern
- Static collision geometry for robot interaction
- Proper lighting and ground plane
- Compatible with Gazebo Sim (not Classic Gazebo)

### 🔧 Gazebo Sim Plugins Included

- Physics system
- User commands
- Scene broadcaster
- Sensors system (ready for robot sensors)

### ⏭️ Next Phases (Pending Confirmation)

- **Phase 02**: Robot integration (TurtleBot3 Burger)
- **Phase 03**: SLAM configuration
- **Phase 04**: Navigation stack setup

### 📝 Notes

- This world file uses SDF 1.8 format
- Compatible with Gazebo Sim (formerly Ignition Gazebo)
- All walls are static for optimal performance
- Gray color scheme for clear visibility

---

**Status**: ✅ Phase 01 Complete - Awaiting confirmation to proceed to Phase 02

