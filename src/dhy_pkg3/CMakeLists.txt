cmake_minimum_required(VERSION 3.0.2)
project(dhy_pkg3)

find_package(catkin REQUIRED COMPONENTS
  roscpp
  rospy
  dynamic_reconfigure
  geometry_msgs
)

generate_dynamic_reconfigure_options(
cfg/Tutorials.cfg
)

add_executable(dynamic_reconfigure_node src/dynamic_reconfigure.cpp)
add_dependencies(dynamic_reconfigure_node ${PROJECT_NAME}_gencfg)
add_executable(ros_dynamic_speed_node src/ros_dynamic_speed.cpp)
add_dependencies(ros_dynamic_speed_node ${PROJECT_NAME}_gencfg)

target_link_libraries(ros_dynamic_speed_node ${catkin_LIBRARIES})
target_link_libraries(dynamic_reconfigure_node ${catkin_LIBRARIES})

catkin_install_python(PROGRAMS
  scripts/ros_param.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)

catkin_package(
  CATKIN_DEPENDS roscpp rospy dynamic_reconfigure geometry_msgs
)

include_directories(
  ${catkin_INCLUDE_DIRS}
)
