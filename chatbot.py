import re
import random
from knowledge_base import *

class CollegeChatbot:
    def __init__(self):
        self.setup_intents()
        
    def setup_intents(self):
        """Define intents and their patterns"""
        self.intents = {
            'greeting': {
                'patterns': ['hello', 'hi', 'hey', 'good morning', 'good afternoon', 'good evening'],
                'responses': GREETINGS
            },
            'farewell': {
                'patterns': ['bye', 'goodbye', 'see you', 'farewell', 'take care', 'thanks', 'thank you'],
                'responses': FAREWELLS
            },
            'college_info': {
                'patterns': ['college information', 'about college', 'college details', 'tell me about college'],
                'responses': [self.get_college_info]
            },
            'courses': {
                'patterns': ['courses', 'programs', 'degrees', 'what courses', 'course information', 'subjects'],
                'responses': [self.get_course_info]
            },
            'admission': {
                'patterns': ['admission', 'apply', 'application', 'entrance', 'how to apply', 'admission process'],
                'responses': [self.get_admission_info]
            },
            'faculty': {
                'patterns': ['faculty', 'professors', 'teachers', 'staff', 'faculty information'],
                'responses': [self.get_faculty_info]
            },
            'facilities': {
                'patterns': ['facilities', 'library', 'cafeteria', 'gym', 'campus facilities', 'amenities'],
                'responses': [self.get_facilities_info]
            },
            'calendar': {
                'patterns': ['calendar', 'academic calendar', 'exam dates', 'semester dates', 'important dates'],
                'responses': [self.get_calendar_info]
            },
            'services': {
                'patterns': ['student services', 'counseling', 'placement', 'career services', 'support services'],
                'responses': [self.get_services_info]
            },
            'highest_package': {
                'patterns': ['highest package', 'top package', 'best placement', 'highest salary', 'top students', 'placement records'],
                'responses': [self.get_highest_package_info]
            },
            'highest_cgpa': {
                'patterns': ['highest cgpa', 'top cgpa', 'best cgpa', 'academic toppers', 'highest marks', 'academic excellence'],
                'responses': [self.get_highest_cgpa_info]
            }
        }
    
    def preprocess_text(self, text):
        """Clean and preprocess the input text"""
        text = text.lower()
        text = re.sub(r'[^\w\s]', '', text)
        return text
    
    def get_intent(self, user_input):
        """Determine the intent of user input"""
        user_input = self.preprocess_text(user_input)
        
        best_match = None
        best_score = 0
        
        for intent, data in self.intents.items():
            for pattern in data['patterns']:
                if pattern in user_input:
                    score = len(pattern) / len(user_input)
                    if score > best_score:
                        best_score = score
                        best_match = intent
        
        return best_match if best_score > 0.1 else None
    
    def get_college_info(self):
        """Return general college information"""
        info = COLLEGE_INFO
        return f"""
🏫 **{info['name']}**

📅 **Established:** {info['established']}
📍 **Location:** {info['location']}
🌐 **Website:** {info['website']}
📞 **Phone:** {info['phone']}
📧 **Email:** {info['email']}

We are committed to providing quality education and fostering innovation among our students.
        """
    
    def get_course_info(self):
        """Return information about available courses"""
        response = "📚 **Available Courses:**\n\n"
        
        for course_id, course in COURSES.items():
            response += f"**{course['name']}**\n"
            response += f"• Degree: {course['degree']}\n"
            response += f"• Duration: {course['duration']}\n"
            response += f"• Prerequisites: {course['prerequisites']}\n"
            response += f"• Key Subjects: {', '.join(course['subjects'][:3])}...\n\n"
        
        return response
    
    def get_admission_info(self):
        """Return admission information"""
        info = ADMISSION_INFO
        response = "🎓 **Admission Information:**\n\n"
        response += f"📅 **Application Deadline:** {info['application_deadline']}\n"
        response += f"📝 **Entrance Exam:** {info['entrance_exam']}\n"
        response += f"📅 **Exam Date:** {info['exam_date']}\n\n"
        
        response += "📋 **Required Documents:**\n"
        for doc in info['required_documents']:
            response += f"• {doc}\n"
        
        response += f"\n💰 **Fees:**\n"
        response += f"• Application Fee: {info['fees']['application_fee']}\n"
        response += f"• Tuition per Semester: {info['fees']['tuition_per_semester']}\n"
        response += f"• Hostel Fee: {info['fees']['hostel_fee']}\n"
        
        return response
    
    def get_faculty_info(self):
        """Return faculty information"""
        response = "👨‍🏫 **Faculty Information:**\n\n"
        
        for faculty_id, faculty in FACULTY.items():
            response += f"**{faculty['name']}**\n"
            response += f"• Department: {faculty['department']}\n"
            response += f"• Position: {faculty['position']}\n"
            response += f"• Email: {faculty['email']}\n"
            response += f"• Office: {faculty['office']}\n"
            response += f"• Office Hours: {faculty['office_hours']}\n\n"
        
        return response
    
    def get_facilities_info(self):
        """Return campus facilities information"""
        response = "🏢 **Campus Facilities:**\n\n"
        
        for facility_id, facility in FACILITIES.items():
            response += f"**{facility['name']}**\n"
            response += f"• Location: {facility['location']}\n"
            response += f"• Hours: {facility['hours']}\n"
            response += f"• Services: {', '.join(facility['services'])}\n\n"
        
        return response
    
    def get_calendar_info(self):
        """Return academic calendar information"""
        calendar = ACADEMIC_CALENDAR
        response = "📅 **Academic Calendar:**\n\n"
        response += f"🎯 **Semester Start:** {calendar['semester_start']}\n"
        response += f"📝 **Mid-term Exams:** {calendar['mid_term_exams']}\n"
        response += f"📝 **Final Exams:** {calendar['final_exams']}\n"
        response += f"🏖️ **Semester Break:** {calendar['semester_break']}\n"
        response += f"🎓 **Graduation:** {calendar['graduation']}\n"
        
        return response
    
    def get_services_info(self):
        """Return student services information"""
        response = "🤝 **Student Services:**\n\n"
        
        for service_id, service in STUDENT_SERVICES.items():
            response += f"**{service['name']}**\n"
            response += f"• Services: {', '.join(service['services'])}\n"
            response += f"• Contact: {service['contact']}\n"
            response += f"• Hours: {service['hours']}\n\n"
        
        return response
    
    def get_highest_package_info(self):
        """Return highest package students information"""
        info = HIGHEST_PACKAGE_STUDENTS
        response = f"🏆 **{info['achievement']}**\n\n"
        response += f"📅 **Year:** {info['year']}\n"
        response += f"🎯 **Average Top Package:** {info['average_package']}\n\n"
        response += "👨‍🎓 **Top Package Students:**\n\n"
        
        for i, student in enumerate(info['students'], 1):
            response += f"**{i}. {student['name']}**\n"
            response += f"💰 **Package:** {student['package']}\n"
            response += f"🏢 **Company:** {student['company']}\n"
            response += f"💼 **Position:** {student['position']}\n"
            response += f"🎓 **Department:** {student['department']}\n\n"
        
        response += "🌟 **Congratulations to our outstanding students!**\n"
        response += "These achievements reflect the quality of education and training at Aditya University."
        
        return response
    
    def get_highest_cgpa_info(self):
        """Return highest CGPA students information"""
        info = HIGHEST_CGPA_STUDENTS
        response = f"🏅 **{info['achievement']}**\n\n"
        response += f"📅 **Year:** {info['year']}\n"
        response += f"🎯 **Average Top CGPA:** {info['average_cgpa']}\n\n"
        response += "👨‍🎓 **Academic Toppers:**\n\n"
        
        for i, student in enumerate(info['students'], 1):
            response += f"**{i}. {student['name']}**\n"
            response += f"📊 **CGPA:** {student['cgpa']}\n"
            response += f"🎓 **Department:** {student['department']}\n"
            response += f"📚 **Year:** {student['year']}\n"
            response += f"🏆 **Achievements:**\n"
            for achievement in student['achievements']:
                response += f"   • {achievement}\n"
            response += "\n"
        
        response += "🌟 **Congratulations to our academic achievers!**\n"
        response += "These students exemplify academic excellence and dedication at Aditya University."
        
        return response
    
    def get_individual_student_info(self, student_name):
        """Get information about a specific student"""
        student_name_lower = student_name.lower()
        
        # Check in highest package students
        for student in HIGHEST_PACKAGE_STUDENTS['students']:
            if student['name'].lower() == student_name_lower:
                response = f"👨‍🎓 **{student['name']}** - Top Placement Achiever\n\n"
                response += f"💰 **Package:** {student['package']}\n"
                response += f"🏢 **Company:** {student['company']}\n"
                response += f"💼 **Position:** {student['position']}\n"
                response += f"🎓 **Department:** {student['department']}\n\n"
                response += f"🌟 **Achievement:** One of Aditya University's highest package recipients in 2024!"
                return response
        
        # Check in highest CGPA students
        for student in HIGHEST_CGPA_STUDENTS['students']:
            if student['name'].lower() == student_name_lower:
                response = f"👨‍🎓 **{student['name']}** - Academic Topper\n\n"
                response += f"📊 **CGPA:** {student['cgpa']}\n"
                response += f"🎓 **Department:** {student['department']}\n"
                response += f"📚 **Year:** {student['year']}\n\n"
                response += f"🏆 **Achievements:**\n"
                for achievement in student['achievements']:
                    response += f"   • {achievement}\n"
                response += f"\n🌟 **Recognition:** One of Aditya University's top academic performers in 2024!"
                return response
        
        return f"I don't have specific information about {student_name}. You can ask me about our top students: Chandu, Akshay, Venkat (placements) or Pavan, Charan, Kumar (academic toppers)."
    
    def get_individual_faculty_info(self, faculty_name):
        """Get information about a specific faculty member"""
        faculty_name_lower = faculty_name.lower().replace(" ", "")
        
        for faculty_id, faculty in FACULTY.items():
            faculty_full_name = faculty['name'].lower().replace("dr. ", "").replace(" ", "")
            if faculty_name_lower in faculty_full_name or faculty_full_name in faculty_name_lower:
                response = f"👨‍🏫 **{faculty['name']}**\n\n"
                response += f"🏢 **Department:** {faculty['department']}\n"
                response += f"💼 **Position:** {faculty['position']}\n"
                response += f"📧 **Email:** {faculty['email']}\n"
                response += f"🏠 **Office:** {faculty['office']}\n"
                response += f"🕒 **Office Hours:** {faculty['office_hours']}\n\n"
                response += f"📚 **About:** {faculty['name']} is a dedicated faculty member at Aditya University, contributing to excellence in {faculty['department']}."
                return response
        
        return f"I don't have specific information about {faculty_name}. You can ask me about our faculty: Dr. Ravi Teja, Dr. Priya Sharma, or Dr. Venkat Reddy."
    
    def get_response(self, user_input):
        """Generate response based on user input"""
        if not user_input.strip():
            return "Please ask me something about our college!"
        
        intent = self.get_intent(user_input)
        
        if intent:
            responses = self.intents[intent]['responses']
            if callable(responses[0]):
                return responses[0]()
            else:
                return random.choice(responses)
        else:
            # Check for specific keywords and provide relevant information
            user_input_lower = user_input.lower()
            
            if any(word in user_input_lower for word in ['computer science', 'cse', 'programming', 'computer engineering']):
                return self.get_specific_course_info('computer_engineering')
            elif any(word in user_input_lower for word in ['information technology', 'it', 'software']):
                return self.get_specific_course_info('information_technology')
            elif any(word in user_input_lower for word in ['mechanical', 'mechanical engineering']):
                return self.get_specific_course_info('mechanical_engineering')
            elif any(word in user_input_lower for word in ['electrical', 'eee', 'electronics']):
                return self.get_specific_course_info('electrical_engineering')
            elif any(word in user_input_lower for word in ['civil', 'civil engineering']):
                return self.get_specific_course_info('civil_engineering')
            elif any(word in user_input_lower for word in ['business', 'bba', 'management']):
                return self.get_specific_course_info('business_administration')
            elif any(word in user_input_lower for word in ['mba', 'master', 'masters']):
                return self.get_specific_course_info('mba')
            elif any(word in user_input_lower for word in ['library', 'books']):
                return self.get_specific_facility_info('library')
            elif any(word in user_input_lower for word in ['cafeteria', 'food', 'dining']):
                return self.get_specific_facility_info('cafeteria')
            elif any(word in user_input_lower for word in ['gym', 'fitness', 'sports', 'sports complex']):
                return self.get_specific_facility_info('sports_complex')
            elif any(word in user_input_lower for word in ['hostel', 'accommodation', 'residence']):
                return self.get_specific_facility_info('hostels')
            # Check for individual student queries first
            elif any(phrase in user_input_lower for phrase in ['who is chandu', 'about chandu', 'tell me about chandu']):
                return self.get_individual_student_info('Chandu')
            elif any(phrase in user_input_lower for phrase in ['who is akshay', 'about akshay', 'tell me about akshay']):
                return self.get_individual_student_info('Akshay')
            elif any(phrase in user_input_lower for phrase in ['who is venkat', 'about venkat', 'tell me about venkat']):
                return self.get_individual_student_info('Venkat')
            elif any(phrase in user_input_lower for phrase in ['who is pavan', 'about pavan', 'tell me about pavan']):
                return self.get_individual_student_info('Pavan')
            elif any(phrase in user_input_lower for phrase in ['who is charan', 'about charan', 'tell me about charan']):
                return self.get_individual_student_info('Charan')
            elif any(phrase in user_input_lower for phrase in ['who is kumar', 'about kumar', 'tell me about kumar']):
                return self.get_individual_student_info('Kumar')
            # Faculty queries
            elif any(phrase in user_input_lower for phrase in ['who is ravi teja', 'about ravi teja', 'tell me about ravi teja', 'dr ravi teja', 'raviteja']):
                return self.get_individual_faculty_info('Ravi Teja')
            elif any(phrase in user_input_lower for phrase in ['who is priya', 'about priya', 'tell me about priya', 'dr priya', 'priya sharma']):
                return self.get_individual_faculty_info('Priya Sharma')
            elif any(phrase in user_input_lower for phrase in ['who is venkat reddy', 'about venkat reddy', 'tell me about venkat reddy', 'dr venkat']):
                return self.get_individual_faculty_info('Venkat Reddy')
            # General queries about groups
            elif any(word in user_input_lower for word in ['highest package', 'top package', 'best placement', 'placement record']) and not any(name in user_input_lower for name in ['chandu', 'akshay', 'venkat']):
                return self.get_highest_package_info()
            elif any(word in user_input_lower for word in ['highest cgpa', 'top cgpa', 'best cgpa', 'academic toppers', 'highest marks']) and not any(name in user_input_lower for name in ['pavan', 'charan', 'kumar']):
                return self.get_highest_cgpa_info()
            else:
                return random.choice(DEFAULT_RESPONSES)
    
    def get_specific_course_info(self, course_id):
        """Get detailed information about a specific course"""
        if course_id in COURSES:
            course = COURSES[course_id]
            response = f"📚 **{course['name']} Program:**\n\n"
            response += f"🎓 **Degree:** {course['degree']}\n"
            response += f"⏱️ **Duration:** {course['duration']}\n"
            response += f"📋 **Prerequisites:** {course['prerequisites']}\n\n"
            response += f"📖 **Subjects Covered:**\n"
            for subject in course['subjects']:
                response += f"• {subject}\n"
            return response
        return "Course information not found."
    
    def get_specific_facility_info(self, facility_id):
        """Get detailed information about a specific facility"""
        if facility_id in FACILITIES:
            facility = FACILITIES[facility_id]
            response = f"🏢 **{facility['name']}:**\n\n"
            response += f"📍 **Location:** {facility['location']}\n"
            response += f"🕒 **Hours:** {facility['hours']}\n\n"
            response += f"🔧 **Services Available:**\n"
            for service in facility['services']:
                response += f"• {service}\n"
            return response
        return "Facility information not found."
