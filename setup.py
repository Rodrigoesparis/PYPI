from setuptools import setup
import pathlib
 
# Carpeta raíz del proyecto
BASE_DIR = pathlib.Path(__file__).parent
 
# Leer el README
README = (BASE_DIR / "README.md").read_text()
 
setup(
    name="pypy_Rodrigo",
    version="0.0.1",
    description="Hola mundo con PySide6",
    long_description=README,
    long_description_content_type="text/markdown",
    author="Rodrigo",
    author_email="rodrigoesparis@email.com",
    license="MIT",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    packages=["pypi_Rodrigo"],
    include_package_data=True,
    install_requires=["PySide6"],
    entry_points={
        "console_scripts": [
            "pypi_Rodrigo=pypi_Rodrigo.hola_mundo:main"
        ]
    },
)