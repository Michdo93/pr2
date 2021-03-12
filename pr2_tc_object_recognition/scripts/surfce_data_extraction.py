#!/usr/bin/env python
# -*- coding: utf-8 -*-

import rospy
import numpy

from visualization_msgs.msg import Marker

class SurfaceObjectFilter:

   def __init__(self):

      self.surface_topic = "/surface_objects"
      self._check_surface_ready()
      rospy.Subscriber(self.surface_topic, Marker, self.surface_callback)
     
      rospy.loginfo('Ready to detect!')

    def _check_surface_ready(self):
        self._surface_data = None
        while self._surface_data is None and not rospy.is_shutdown():
            try:
                self._surface_data = rospy.wait_for_message(self.surface_topic, Marker, timeout=1.0)
                rospy.logdebug("Current "+self.surface_topic+" READY=>" + str(self._surface_data))

            except:
                rospy.logerr("Current "+self.surface_topic+" not ready yet, retrying.")

    def look_for_table_surface(self, table_height):
        """
        surface_X
        surface_X_object_Y_axes
        """

   def run(self):
      # run while ROS runs
      while not rospy.is_shutdown():
         # only run if there's an image present
         if self._current_image is not None and self._current_pc is not None:
            try:

                # convert image from the subscriber into an OpenCV image
                scene = self._bridge.imgmsg_to_cv2(self._current_image, 'rgb8')

                ymin = 200
                xmin = 200
                ymax = 300
                xmax = 300
                y_center = int(ymax - ((ymax - ymin) / 2))
                x_center = int(xmax - ((xmax - xmin) / 2))
                print(type(y_center))
                print(type(x_center))

                pc_list = list(
                    pc2.read_points(self._current_pc,
                                    skip_nans=True,
                                    field_names=('x', 'y', 'z'),
                                    uvs=[(x_center, y_center)]))
                # pc_list =  pc2.read_points(self._current_pc,
                #                     skip_nans=True,
                #                     field_names=('x', 'y', 'z'),
                #                     uvs=[(x_center, y_center)])
                print(pc_list)

                if len(pc_list) > 0:
                    point_x, point_y, point_z = pc_list[0]

                
            except CvBridgeError as e:
               print(e)


if __name__ == '__main__':
   rospy.init_node('point_cloud_test_node', log_level=rospy.DEBUG)

   try:
      Detector().run()
   except KeyboardInterrupt:
      rospy.loginfo('Shutting down')

/surface_objects [visualization_msgs/Marker]