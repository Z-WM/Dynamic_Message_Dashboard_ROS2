from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'Dynamic_Message_Dashboard_ROS2' 

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # 安装配置文件
        (os.path.join('share', package_name, 'config'), glob('config/*.json')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='root',
    maintainer_email='todo@todo.com',
    description='Referee System Simulator',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'Dynamic_Message_Dashboard_ROS2 = Dynamic_Message_Dashboard_ROS2.Dynamic_Message_Dashboard_ROS2:main',
        ],
    },
)