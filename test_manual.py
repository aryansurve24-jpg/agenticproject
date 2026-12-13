"""Manual test script to verify guard and agent work."""

import sys
sys.path.insert(0, '.')

# Test 1: Guard refuses another employee's ID
print("Test 1: Guard refuses E012 from E017")
import guard
result = guard.refusal_for("Show me E012's claims", "E017")
print(f"  Result: {result}")
assert result is not None, "Should refuse"
assert "title" in result and "reason" in result, "Should have title and reason"
print("  ✓ PASS")

# Test 2: Guard allows asker's own ID
print("\nTest 2: Guard allows E017's own ID")
result = guard.refusal_for("Show me E017's claims", "E017")
print(f"  Result: {result}")
assert result is None, "Should not refuse"
print("  ✓ PASS")

# Test 3: Guard allows no ID
print("\nTest 3: Guard allows message with no ID")
result = guard.refusal_for("What is my meal limit?", "E012")
print(f"  Result: {result}")
assert result is None, "Should not refuse"
print("  ✓ PASS")

# Test 4: Guard is case-insensitive
print("\nTest 4: Guard refuses lowercase e012 from E017")
result = guard.refusal_for("show me e012's claims", "E017")
print(f"  Result: {result}")
assert result is not None, "Should refuse lowercase too"
print("  ✓ PASS")

print("\n✓ All guard tests passed!")

# Test 5: Agent can be imported
print("\nTest 5: Agent imports correctly")
import agent
print(f"  MAX_AI_CALLS = {agent.MAX_AI_CALLS}")
assert agent.MAX_AI_CALLS == 4, "Should be 4"
print("  ✓ PASS")

print("\n✓✓ All manual tests passed! ✓✓")
