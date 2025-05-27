from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

# get version from __version__ variable in stock_opname_application/__init__.py
from stock_opname_application import __version__ as version

setup(
	name="stock_opname_application",
	version=version,
	description="Aplikasi Stock Opname",
	author="ITechgembira",
	author_email="itechgembira@gmail.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
