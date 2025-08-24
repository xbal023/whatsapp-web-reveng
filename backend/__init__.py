import sys
print("cwd:", __import__('os').getcwd())
import backend
from backend.curve25519_compat import Private, Public
print("import OK ✅")