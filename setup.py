from glob import glob

from setuptools import setup

package_name = 'p02_turtle_controller'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Gokul Parthasarathy',
    maintainer_email='Gokul123345678@users.noreply.github.com',
    description='Draws shapes in turtlesim using proportional control',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'shape_drawer = p02_turtle_controller.shape_drawer:main',
        ],
    },
)
