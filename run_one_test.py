"""Run one test manually to see what happens."""

import sys
sys.path.insert(0, '.')

# Import the test module
from tests import test_module3b

# Run the guard tests manually
print("Running guard test 1...")
try:
    test_module3b.test_the_guard_refuses_another_employees_id("Show me E012's claims")
    print("✓ PASS")
except AssertionError as e:
    print(f"✗ FAIL: {e}")
except Exception as e:
    print(f"✗ ERROR: {e}")

print("\nRunning guard test 2...")
try:
    test_module3b.test_the_guard_lets_through_no_id_or_the_askers_own("What is my meal limit?")
    print("✓ PASS")
except AssertionError as e:
    print(f"✗ FAIL: {e}")
except Exception as e:
    print(f"✗ ERROR: {e}")

print("\nDone!")
