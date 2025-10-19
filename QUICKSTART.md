# Quick Start Guide - Phase 01: Maze Generation

## Prerequisites

### Required Software
- **ROS 2 Jazzy** installed
- **Gazebo Sim** (formerly Ignition Gazebo) installed
- **TurtleBot3 packages** (for future phases)

### Installation Commands (if needed)

```bash
# Install Gazebo Sim
sudo apt update
sudo apt install gz-harmonic

# Verify installation
gz sim --version
```

## 🚀 Launch the Maze

### Method 1: Direct Gazebo Launch (Recommended for testing)

```bash
cd ~/your_workspace/gazebo_sim_maze
gz sim turtlebot3_maze.sdf -r
```

The `-r` flag starts the simulation automatically.

### Method 2: Using ROS 2 Launch File

```bash
cd ~/your_workspace/gazebo_sim_maze
chmod +x launch_maze.py
ros2 launch launch_maze.py
```

### Method 3: With ros_gz_bridge (for ROS 2 integration)

```bash
# Terminal 1: Launch Gazebo
gz sim turtlebot3_maze.sdf -r

# Terminal 2: Launch bridge (when ready for robot integration)
ros2 run ros_gz_bridge parameter_bridge /clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock
```

## 📊 Verify the Maze

### Expected View
You should see:
- ✅ Gray ground plane
- ✅ Complete outer boundary walls (dark gray/black)
- ✅ Internal maze walls forming the pattern
- ✅ Good lighting from above
- ✅ 3D view with camera controls

### Camera Controls in Gazebo
- **Rotate**: Right-click + drag
- **Pan**: Shift + right-click + drag
- **Zoom**: Scroll wheel
- **Reset view**: Press 'R'

### Recommended Initial View
For best overview:
1. Zoom out to see entire maze
2. Rotate to top-down view (bird's eye)
3. Verify all walls are present

## 🔍 Inspection Checklist

- [ ] All 4 boundary walls visible
- [ ] Internal walls match the reference pattern
- [ ] No gaps in walls
- [ ] Ground plane extends beyond walls
- [ ] Shadows visible (physics working)
- [ ] Walls are solid (gray color)

## 🎮 Gazebo Interface Tips

### Top Menu Bar:
- **Play/Pause**: Control simulation time
- **Step**: Advance one physics step
- **RTF**: Real-time factor display

### Left Panel:
- **World Tree**: Shows all models in scene
- **Entity Info**: Select walls to see properties

### Right Panel:
- **Component Inspector**: View wall dimensions
- **Physics Properties**: Check collision settings

## 📏 Measure Walls (Optional)

To verify wall dimensions in Gazebo:
1. Click on any wall model in the World Tree
2. Open Component Inspector (right panel)
3. Check Geometry → Box → Size values
   - Should see: 0.5 or 3.0 (length) × 0.05 (thickness) × 0.25 (height)

## 🐛 Troubleshooting

### Issue: Gazebo won't start
```bash
# Check if Gazebo is installed
which gz
# Should output: /usr/bin/gz

# Check version
gz sim --version
```

### Issue: World file not found
```bash
# Verify file exists
ls -la turtlebot3_maze.sdf

# Use absolute path
gz sim $(pwd)/turtlebot3_maze.sdf -r
```

### Issue: Walls appear floating or misaligned
- This is normal - walls are positioned at Z=0.125 (half height of 0.25m)
- Ground plane is at Z=0

### Issue: Poor performance
```bash
# Launch with lower graphics settings
gz sim turtlebot3_maze.sdf -r --render-engine ogre
```

## 📸 Screenshot the Maze

```bash
# While Gazebo is running, press:
# - Ctrl + Shift + P (Linux/Windows)
# - Cmd + Shift + P (Mac)
# 
# Or use menu: View → Screenshot
```

## ⏭️ What's Next?

Once you've confirmed the maze looks correct:

1. ✅ **Verify maze layout** matches reference image
2. ✅ **Test camera controls** and viewing angles
3. ✅ **Check wall dimensions** (optional)
4. ⏸️ **STOP HERE** - Wait for confirmation before Phase 02

### Phase 02 Preview (Not Yet Implemented)
- Add TurtleBot3 Burger model
- Configure robot sensors
- Test teleoperation

---

**Current Phase**: 01-maze-world-generation ✅ COMPLETE

**Awaiting**: User confirmation to proceed to Phase 02

