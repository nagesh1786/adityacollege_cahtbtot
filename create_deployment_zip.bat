@echo off
echo 📦 Creating deployment package...

:: Create a temporary directory for deployment files
mkdir deployment_package 2>nul

:: Copy essential files
copy app.py deployment_package\
copy chatbot.py deployment_package\
copy knowledge_base.py deployment_package\
copy requirements.txt deployment_package\
copy Procfile deployment_package\
copy README.md deployment_package\
copy LICENSE deployment_package\

:: Copy directories
xcopy templates deployment_package\templates\ /E /I /Y
xcopy static deployment_package\static\ /E /I /Y

:: Create zip file (requires PowerShell)
powershell -command "Compress-Archive -Path 'deployment_package\*' -DestinationPath 'college_chatbot_deployment.zip' -Force"

:: Clean up
rmdir deployment_package /s /q

echo ✅ Deployment package created: college_chatbot_deployment.zip
echo 📤 You can now upload this zip file to any hosting platform!
pause
