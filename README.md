# 🎓 College Chatbot

A modern, interactive chatbot designed for college purposes to help students, faculty, and visitors get quick answers to common questions about your institution.

![Chatbot Demo](https://img.shields.io/badge/Status-Active-brightgreen) ![Python](https://img.shields.io/badge/Python-3.11+-blue) ![Flask](https://img.shields.io/badge/Flask-2.3.3-lightgrey)

## ✨ Features

- 🎓 **Course Information**: Get details about courses, schedules, and prerequisites
- 📝 **Admission Queries**: Information about admission procedures and requirements
- 🏢 **Campus Facilities**: Details about library, labs, cafeteria, and other facilities
- 📅 **Academic Calendar**: Important dates, exam schedules, and events
- 👨‍🏫 **Faculty Information**: Contact details and office hours
- 🤝 **Student Services**: Information about various student support services
- 💬 **Interactive UI**: Modern, responsive chat interface
- 🚀 **Easy Deployment**: Ready for GitHub Pages, Heroku, or any cloud platform

## 🚀 Quick Start

### Local Development

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/yourusername/college-chatbot.git
   cd college-chatbot
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**:
   ```bash
   python app.py
   ```
   Or use the batch file on Windows:
   ```bash
   start_chatbot.bat
   ```

4. **Access the Chatbot**:
   Open your browser and go to `http://localhost:5000`

### 🌐 Deploy to GitHub & Cloud Platforms

#### Deploy to Heroku
1. Create a Heroku account and install Heroku CLI
2. Login to Heroku: `heroku login`
3. Create a new app: `heroku create your-college-chatbot`
4. Deploy: `git push heroku main`

#### Deploy to Railway
1. Connect your GitHub repository to Railway
2. Railway will automatically detect and deploy your Flask app

#### Deploy to Render
1. Connect your GitHub repository to Render
2. Create a new Web Service
3. Use `python app.py` as the start command

## 📁 Project Structure

```
college-chatbot/
├── app.py                 # Main Flask application
├── chatbot.py            # Chatbot logic and NLP processing
├── knowledge_base.py     # College-specific knowledge base
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── Procfile             # For Heroku deployment
├── runtime.txt          # Python version specification
├── start_chatbot.bat    # Windows startup script
├── .gitignore           # Git ignore file
├── static/
│   ├── style.css        # Modern CSS styling
│   └── script.js        # Interactive JavaScript
├── templates/
│   └── index.html       # Main chat interface
└── README.md            # This file
```

## 🎨 Customization

### Update College Information
Edit `knowledge_base.py` to customize:
- College details and contact information
- Course offerings and descriptions
- Faculty information
- Campus facilities
- Academic calendar
- Admission requirements

### Modify Chatbot Behavior
Edit `chatbot.py` to:
- Add new intents and responses
- Improve NLP processing
- Add new conversation flows

### Customize Appearance
Edit `static/style.css` and `templates/index.html` to:
- Change colors and themes
- Modify layout and design
- Add your college branding

## 🛠️ Technologies Used

- **Backend**: Flask (Python 3.11+)
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **NLP**: NLTK, scikit-learn
- **UI/UX**: Modern responsive design with animations
- **Deployment**: Heroku, Railway, Render compatible

## 📱 Features in Detail

### Smart Intent Recognition
- Natural language processing for understanding user queries
- Context-aware responses
- Fallback mechanisms for unknown queries

### Interactive UI
- Real-time chat interface
- Typing indicators
- Quick action buttons
- Mobile-responsive design
- Dark/light theme support

### Extensible Architecture
- Modular design for easy feature additions
- Configuration-based customization
- API-ready structure

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit your changes: `git commit -am 'Add some feature'`
4. Push to the branch: `git push origin feature-name`
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

If you encounter any issues or have questions:
1. Check the [Issues](https://github.com/yourusername/college-chatbot/issues) page
2. Create a new issue with detailed information
3. Contact the maintainers

## 🎯 Future Enhancements

- [ ] Integration with college databases
- [ ] Multi-language support
- [ ] Voice chat capabilities
- [ ] Mobile app version
- [ ] Analytics dashboard
- [ ] AI-powered responses with GPT integration

---

**Made with ❤️ for educational institutions**

Enjoy using your college chatbot! 🎓🤖
# adityacollege_chatbot
# adityacollege_cahtbtot
