import subprocess
import sys

result = subprocess.run(
    [sys.executable, "-m", "unittest", "test_main", "-v"],
    cwd=r"C:\Users\kz998\Desktop\MakeFun4B\work\u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364\bot",
    capture_output=True,
    text=True
)

print(result.stdout)
print(result.stderr)

# Print return code
if result.returncode == 0:
    print("\n✓ All tests passed!")
else:
    print(f"\n✗ Tests failed with return code {result.returncode}")
