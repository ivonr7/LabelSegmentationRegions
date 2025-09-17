from setuptools import setup, find_packages

setup(
    name="label_regions",
    version="0.1.0",
    author="Isaac",
    author_email="ivonriedemann@gmail.com",
    description="Label Segmentation mask with IDS",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/label_regions",
    license="MIT",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=open("requirements.txt").readlines(),
    entry_points={
        "console_scripts": [
            # example CLI if you want:
            # "label-regions=label_regions.label_regions:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)