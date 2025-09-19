from setuptools import setup, find_packages

setup(name='logger',
      version='1.0.0',
      description='Standardized logging to file, system log and screen',
      author='Keith Berson',
      author_email='kberson@epc-instore.com',
      long_description=open('src/README.md').read(),
      long_description_content_type='text/markdown',
      packages=find_packages('src'),
      package_dir={'': 'src'},
      install_requires=[],
      classifiers=[ 
                   "Programming Language :: Python :: 3",
                    "Operating System :: Linux",
                    "License :: Other/Proprietary License", 
                   ],

      )


