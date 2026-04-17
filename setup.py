from setuptools import find_packages, setup

package_name = 'ros_start'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='su-laptop-19',
    maintainer_email='ichiharu466@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
       'console_scripts': [
               # <command_name> = <package_name>.<file_name>:main
               'talker = ros_start.talker:main',
               'listener = ros_start.listener:main',
               'publish_vel = ros_start.publish_vel:main',
               'subscribe_odom = ros_start.subscribe_odom:main', #ここを追記
               'kadai = ros_start.kadai:main',
       ],
},
)
