@echo off
echo Killing old python processes...
taskkill /IM python.exe /F 2>nul
echo.
echo Starting Django Development Server...
:: ডিরেক্টরি নিশ্চিত করতে স্ক্রিপ্টের নিজস্ব পাথে শিফট করা
cd /d "%~dp0"
venv\Scripts\python.exe manage.py runserver
echo.
echo --------------------------------------------------
echo সার্ভার ক্র্যাশ করেছে বা রান হতে পারেনি। ওপরের এররটি দেখুন।
echo --------------------------------------------------
pause