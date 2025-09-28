@echo off
echo Starting College Chatbot...
echo.
echo Installing/Updating dependencies...
pip install -r requirements.txt
echo.
echo Starting the chatbot server...
echo Open your browser and go to: http://localhost:5000
echo.
python app.py
pause
