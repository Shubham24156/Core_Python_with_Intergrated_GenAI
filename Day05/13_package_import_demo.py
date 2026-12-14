# Import a package whose __init__.py exposes its public members.
import training_package
print('App:', training_package.app)
print('Port:', training_package.port)
print('Summary:', training_package.describe())
from training_package.tools import uppercase
print('Nested module:', uppercase('hello'))
