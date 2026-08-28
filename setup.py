from setuptools import setup
import os
from glob import glob

package_name = 'mobile_robot_sim'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*.xacro')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Nishant Patle',
    maintainer_email='nishant@todo.todo',
    description='ROS 2 Autonomous Mobile Robot Simulation',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'obstacle_avoidance = mobile_robot_sim.obstacle_avoidance:main',
            'vision_node = mobile_robot_sim.vision_node:main',
        ],
    },
)
