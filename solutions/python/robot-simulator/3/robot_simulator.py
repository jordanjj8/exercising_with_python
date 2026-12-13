"""notes:
The robots have three possible movements:

- turn right
- turn left
- advance

Robots are placed on a hypothetical infinite grid, facing a particular direction (north, east, south, or west) at a set of {x,y} coordinates,
e.g., {3,8}, with coordinates increasing to the north and east.

The robot then receives a number of instructions, at which point the testing facility verifies the robot's new position, and in which direction it is pointing.

- The letter-string "RAALAL" means:
  - Turn right
  - Advance twice
  - Turn left
  - Advance once
  - Turn left yet again
- Say a robot starts at {7, 3} facing north.
  Then running this stream of instructions should leave it at {9, 4} facing west.

  y ^ east
  x ^ north

7,3 (face: N)
R. (face: E)
9,3 (face E)
L (face : N)
9,4 face: N
L face West


        y+
        N
        r
x- W        E  x+
        S
        y-
"""

# Globals for the directions
# Change the values as you see fit
EAST = 1
NORTH = 0
WEST = 3
SOUTH = 2

class Robot:
    """
    Class to simulate robot movement

    x+ -> east
    x- -> west
    y+ -> north
    y- -> south
    """
    def __init__(self, direction=NORTH, x_pos=0, y_pos=0):
        self.coordinates: tuple = (x_pos, y_pos)
        self.direction = direction
        self.valid_actions = ["L", "R", "A"]
        self.steps = {NORTH: (0,1), EAST: (1,0), SOUTH: (0, -1), WEST: (-1,0)}

    def move(self, instructions: str):
        # iterate through action 
        # check valid cases: L R A 
        for action in instructions:
            if action not in self.valid_actions:
                raise RuntimeError("invalid action")
            # if a, change coordinate
            if action == "A":
                step_x, step_y = self.steps[self.direction]
                x_cur, y_cur = self.coordinates
                self.coordinates = x_cur + step_x, y_cur + step_y
                print(f"new coordinate: {self.coordinates}")

            # if l or r, change direction
            elif action == "R":
                self.direction = (self.direction +1) % 4
                print(f"new direction: {self.direction}")
            elif action == "L":
                self.direction = (self.direction - 1) % 4
                print(f"new direction: {self.direction}")