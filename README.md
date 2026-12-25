# ROS 2 Turtle Artist

I made this project to learn how a robot moves to a point on its own. The turtle in turtlesim draws a star, a square or the letter G. I only give it the corner points, and it works out how to turn and drive to each one.

I am an MSc Artificial Intelligence and Robotics student, and this is one of my first ROS 2 projects.

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- turtlesim

If you don't have turtlesim, install it with:

```bash
sudo apt update
sudo apt install ros-humble-turtlesim python3-colcon-common-extensions
```

## How to run it

**1. Make a workspace and download the project**

```bash
mkdir -p ~/turtle_ws/src
cd ~/turtle_ws/src
git clone https://github.com/Gokul123345678/ros2-turtle-artist.git
```

**2. Build it**

You need to go back to the workspace folder first. Don't build from inside the project folder.

```bash
cd ~/turtle_ws
source /opt/ros/humble/setup.bash
colcon build --symlink-install
```

**3. Source it and start**

```bash
source install/setup.bash
ros2 launch p02_turtle_controller demo.launch.py shape:=star
```

A blue window opens and the turtle starts drawing. When it is done, the terminal says `Shape finished`.

## Try the other shapes

```bash
ros2 launch p02_turtle_controller demo.launch.py shape:=square
ros2 launch p02_turtle_controller demo.launch.py shape:=letter_g
```

Stop the first one with `Ctrl+C` before you start another.

## Change how it turns

While the turtle is moving, open a second terminal and run:

```bash
source /opt/ros/humble/setup.bash
ros2 param set /shape_drawer k_angular 2.0
```

A small number makes it turn slowly. A very big number makes it shake, because it turns too far and has to correct itself again and again.

## How it works

Think about walking to a door. You look at it, turn towards it, walk, and slow down when you get close. The turtle does the same thing 50 times a second:

1. It reads its position from `/turtle1/pose`.
2. It finds the distance and the angle to the next point.
3. It turns first, then drives forward. If the error is big, it moves faster. If the error is small, it slows down.
4. When it is close enough, it goes to the next point.

This is called proportional control, the P in PID. The code is in `p02_turtle_controller/shape_drawer.py`.

| Name | Type | What it does |
|---|---|---|
| `/turtle1/pose` | Topic | Tells me where the turtle is |
| `/turtle1/cmd_vel` | Topic | Sends the speed to the turtle |
| `/turtle1/set_pen` | Service | Lifts the pen or puts it down |

## A mistake I made

I got this error at first:

```text
bash: install/setup.bash: No such file or directory
```

I was inside the project folder and I had not built anything yet. If you see it, go to the workspace folder, run `colcon build`, and then source again.

## What I want to add next

- Draw my full name
- Add the I and D parts to make a full PID controller
- Use the same idea on a real two-wheeled robot

## Contact

Gokul Parthasarathy, [GitHub](https://github.com/Gokul123345678)

If something doesn't work for you, please open an issue.

## License

MIT
