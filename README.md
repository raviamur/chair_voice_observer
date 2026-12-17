# Chair Voice Observer v0.1

Passive navigation announcement node for the ODESC chair.

## Input

/navigate_to_pose/_action/status
Type: action_msgs/msg/GoalStatusArray

## Output

/voice_announcement
Type: std_msgs/msg/String

## Announcements

- Goal accepted: Proceeding to the destination.
- Goal succeeded: We have arrived.
- Goal cancelled: Navigation cancelled.
- Goal aborted: Unable to reach the destination.

## Verified

Start and destination arrival announcements tested
successfully on the chair with Nav2 and Google Home Max.

## Run

ros2 run chair_voice_observer navigation_observer

## Design

Read-only observer. No motor or navigation control authority.

## Future development

- Named destinations
- Obstruction detection
- Waiting and resumption announcements
- Multi-waypoint navigation
