from setuptools import setup

setup(
	name="codepile",
	version="1",
	py_modules=["main"],
	install_requires=[],
	entry_points={
		'console_scripts': [
			'codepile=main:main',
		],
	},
)
