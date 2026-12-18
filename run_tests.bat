@echo off
cd "C:\Users\kz998\Desktop\MakeFun4B\work\u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364\bot"
python -m unittest test_main -v > test_output.txt 2>&1
type test_output.txt
