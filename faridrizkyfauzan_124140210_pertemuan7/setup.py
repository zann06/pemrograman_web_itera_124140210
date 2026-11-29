"""
Setup configuration for Category Product API
Nama: Farid Rizky Fauzan
NIM: 124140210
Kelas: RA
"""
import os
from setuptools import setup, find_packages

here = os.path.abspath(os.path.dirname(__file__))

requires = [
    'pyramid>=2.0.2',
    'pyramid-debugtoolbar>=4.12',
    'pyramid-jinja2',
    'pyramid-retry',
    'pyramid-tm',
    'sqlalchemy>=2.0.31',
    'psycopg2-binary>=2.9.10',
    'alembic>=1.13.0',
    'marshmallow>=3.19.0,<4.0.0',
    'python-dotenv>=1.0.0',
    'waitress>=3.0.0',
    'zope.sqlalchemy',
]

tests_require = [
    'pytest>=7.4.0',
    'webtest>=3.0.0',
]

setup(
    name='category_product_api',
    version='1.0.0',
    description='REST API for Category and Product Management - Pertemuan 7 PAW',
    author='Farid Rizky Fauzan',
    author_email='124140210@student.itera.ac.id',
    classifiers=[
        'Programming Language :: Python',
        'Framework :: Pyramid',
        'Topic :: Internet :: WWW/HTTP :: WSGI :: Application',
    ],
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    extras_require={
        'testing': tests_require,
    },
    install_requires=requires,
    entry_points={
        'paste.app_factory': [
            'main = category_product_api:main',
        ],
        'console_scripts': [
            'initialize_db = category_product_api.scripts.initialize_db:main',
        ],
    },
)
