"""
Pytest Configuration & Fixtures
Setup database testing dengan SQLite in-memory
"""
import pytest
import transaction
from pyramid import testing
from pyramid.paster import get_appsettings

from category_product_api import main
from category_product_api.models import get_engine, get_session_factory, get_tm_session
from category_product_api.models.meta import Base


@pytest.fixture(scope='session')
def app_settings():
    """Load application settings for testing."""
    settings = get_appsettings('development.ini')
    settings['sqlalchemy.url'] = 'sqlite:///:memory:'
    return settings


@pytest.fixture(scope='session')
def app(app_settings):
    """Create test application."""
    return main({}, **app_settings)


@pytest.fixture
def testapp(app, app_settings):
    """Create WebTest TestApp."""
    from webtest import TestApp
    
    # Create tables in test database
    engine = get_engine(app_settings)
    Base.metadata.create_all(engine)
    
    testapp_instance = TestApp(app)
    
    yield testapp_instance
    
    # Drop all tables after test
    Base.metadata.drop_all(engine)


@pytest.fixture(scope='function')
def dbsession(app_settings):
    """Create database session for testing."""
    engine = get_engine(app_settings)
    session_factory = get_session_factory(engine)
    
    # Create all tables
    Base.metadata.create_all(engine)
    
    with transaction.manager:
        dbsession = get_tm_session(session_factory, transaction.manager)
        yield dbsession
    
    # Drop all tables after test
    Base.metadata.drop_all(engine)


@pytest.fixture
def config():
    """Create Pyramid testing configuration."""
    config = testing.setUp()
    yield config
    testing.tearDown()
