import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/dhanush_maverick/Documents/Dhanush_Linux_ws/ur3e-arm-and-gripper-interface-in-gazebo/install/ur3e_hande_bringup'
