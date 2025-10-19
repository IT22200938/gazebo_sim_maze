# Maze Layout Reference

## Visual Representation

```
Grid coordinates (col, row) - Origin at center (0,0)

     -1.5    -1.0    -0.5     0.0     0.5     1.0     1.5  (X-axis)
    ┌───────┬───────┬───────┬───────┬───────┬───────┐
1.5 │ (0,0) │ (1,0)   (2,0)   (3,0)   (4,0)   (5,0) │
    ├───────┼───────┴───────┴───────┴───────┴───────┤
1.0 │ (0,1) │ (1,1) │ (2,1) │ (3,1) │ (4,1) │ (5,1) │
    │       ├───────┼───────┼───────┼───────┼───────┤
0.5 │ (0,2)   (1,2)   (2,2)   (3,2)   (4,2)   (5,2) │
    │       │       │       │       │       ├───────┤
0.0 │ (0,3)   (1,3)   (2,3)   (3,3)   (4,3)   (5,3) │
    │       ├───────┼───────┼───────┼───────┼───────┤
-0.5│ (0,4) │ (1,4)   (2,4)   (3,4)   (4,4)   (5,4) │
    ├───────┤       │       │       ├───────┤       │
-1.0│ (0,5) │ (1,5)   (2,5)   (3,5)   (4,5)   (5,5) │
    └───────┴───────┴───────┴───────┴───────┴───────┘
-1.5                                                    (Y-axis)

Legend:
  ─ = Horizontal wall
  │ = Vertical wall
  ├,┤,┬,┴,┼ = Wall junctions
```

## Wall Coordinates Summary

### Outer Boundary Walls (4 walls)
- **Top**: X from -1.5 to +1.5, Y = +1.525
- **Bottom**: X from -1.5 to +1.5, Y = -1.525
- **Left**: Y from -1.5 to +1.5, X = -1.525
- **Right**: Y from -1.5 to +1.5, X = +1.525

### Internal Walls by Row

#### Row 0 (Top, Y ≈ 1.0 to 1.5)
- Vertical wall at X = -1.0
- Horizontal segments at Y = 1.0

#### Row 1 (Y ≈ 0.5 to 1.0)
- Vertical walls at X = -1.0 and X = -0.5
- Horizontal segments forming continuous wall at Y = 0.5

#### Row 2 (Y ≈ 0.0 to 0.5)
- Single horizontal segment at Y = 0.0, X = 1.0 to 1.5

#### Row 3 (Y ≈ -0.5 to 0.0)
- Multiple horizontal segments at Y = -0.5

#### Row 4 (Y ≈ -1.0 to -0.5)
- Vertical wall at X = -1.0
- Horizontal segments at Y = -1.0

## Cell Dimensions
- Each cell: 0.5m × 0.5m
- Total maze: 3.0m × 3.0m
- Wall thickness: 0.05m
- Wall height: 0.25m

## Suggested Robot Start Position
- **Position**: (-1.25, 1.25, 0.0) - Top-left area
- **Orientation**: 0.0 radians (facing East)

Alternative positions:
- Center: (0.0, 0.0, 0.0)
- Bottom-right: (1.25, -1.25, 0.0)

## Navigation Challenges

This maze provides several interesting navigation scenarios:
1. **Dead ends**: Test backtracking algorithms
2. **Multiple paths**: Test path optimization
3. **Narrow passages**: Test obstacle avoidance
4. **Open spaces**: Test free-space navigation

## Testing Recommendations

1. **SLAM Testing**: Start in corner, map entire maze
2. **Path Planning**: Navigate from one corner to opposite corner
3. **Obstacle Avoidance**: Test tight corridor navigation
4. **Loop Closure**: Test returning to starting position

---

Generated for Phase 01: Maze World Generation

