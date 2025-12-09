from setuptools import Extension, setup


setup(name="foreign", 
      version="1.0.0", 
      description="Module for power matrix", 
      author="wcy", 
      author_email="akulov.max3003@gmail.com", 
      ext_modules=[
          Extension(
              name="foreign", 
              sources=["foreign.c"]
          )
      ])