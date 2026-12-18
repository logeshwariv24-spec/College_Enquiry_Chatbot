
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# College departments
departments = [
    "Civil Engineering",
    "Mechanical Engineering",
    "Electrical and Electronics Engineering",
    "Electronics and Communication Engineering",
    "Electronics and Communication Engineering (Sandwich)",
    "Computer Engineering",
    "Production Engineering",
    "ECG Technology",
    "Fire Technology and Safety",
    "Internet of Things (IoT)",
    "Automation and Robotics",
    "Apparel Designing and Fashion Technology"
]

# Department details
ece_details = {
    "name": "Electronics and Communication Engineering",
    "course": "Diploma in ECE",
    "duration": "3 Years",
    "semesters": "6 Semesters",
    "subjects": [
        "Electronic Devices",
        "Digital Electronics",
        "Communication Systems",
        "Microcontrollers",
        "Electronic Circuits"
    ],
    "practicals": [
        "Electronic Circuit Experiments",
        "Digital Circuit Practice",
        "Communication Experiments"
    ],
    "skills": [
        "Circuit Testing",
        "Soldering",
        "Troubleshooting"
    ],
    "jobs": [
        "Electronics Technician",
        "Testing Technician",
        "Service Engineer",
        "Communication Technician"
    ]
}

ece_sandwich_details = {
    "name": "Electronics and Communication Engineering (Sandwich)",
    "course": "Diploma in ECE (Sandwich)",
    "duration": "3.5 Years",
    "semesters": "7 Semesters",
    "subjects": [
        "Electronic Devices",
        "Digital Electronics",
        "Communication Systems",
        "Microcontrollers",
        "Electronic Circuits"
    ],
    "practicals": [
        "Electronic Circuit Experiments",
        "Digital Circuit Practice",
        "Communication Experiments"
    ],
    "skills": [
        "Circuit Testing",
        "Soldering",
        "Troubleshooting"
    ],
    "jobs": [
        "Electronics Technician",
        "Testing Technician",
        "Service Engineer",
        "Communication Technician"
    ],
    "training": [
        "4th Semester - Industrial Training / Internship",
        "7th Semester - Industrial Training / Internship"
    ]
}


def format_department(details):
    answer = f"""
{details['name'].upper()} - DEPARTMENT DETAILS

Department: {details['name']}
Course: {details['course']}
Duration: {details['duration']}
Total Semesters: {details['semesters']}

Main Subjects:
"""
    for item in details["subjects"]:
        answer += f"- {item}\n"

    answer += "\nPractical Training:\n"
    for item in details["practicals"]:
        answer += f"- {item}\n"

    answer += "\nSkills:\n"
    for item in details["skills"]:
        answer += f"- {item}\n"

    answer += "\nCareer Opportunities:\n"
    for item in details["jobs"]:
        answer += f"- {item}\n"

    answer += (
        "\nHigher Studies:\n"
        "- Relevant lateral-entry engineering programmes, "
        "subject to eligibility\n"
    )

    if "training" in details:
        answer += "\nIndustrial Training:\n"
        for item in details["training"]:
            answer += f"- {item}\n"

    return answer


def chatbot_reply(message):
    question = message.lower().strip()

    # Remove punctuation
    question = question.replace("-", " ")
    question = question.replace(",", " ")
    question = " ".join(question.split())

    # Greetings
    if question in ["hi", "hello", "hey", "hai", "hii"]:
        return (
            "Hello! Welcome to Government Polytechnic College, "
            "Coimbatore. How can I help you?"
        )

    # IMPORTANT: Check Sandwich BEFORE normal ECE
    if (
        "ece sandwich" in question
        or "sandwich ece" in question
        or "sandwich" in question
    ):
        return format_department(ece_sandwich_details)

    # Normal ECE
    if (
        question == "ece"
        or "normal ece" in question
        or "electronics and communication engineering" in question
    ):
        return format_department(ece_details)

    # Department list
    department_words = [
        "department",
        "departments",
        "depatment",
        "depatments",
        "course",
        "courses",
        "branch",
        "branches"
    ]

    if any(word in question.split() for word in department_words):
        result = "OUR COLLEGE DEPARTMENTS:\n\n"
        for department in departments:
            result += f"- {department}\n"
        return result

    # Admission
    if "admission" in question:
        return (
            "For admission details, please contact "
            "Government Polytechnic College, Coimbatore."
        )

    # Fees
    if "fee" in question or "fees" in question:
        return (
            "For the latest fee details, please contact "
            "the college office."
        )

    # Address
    if "address" in question or "location" in question:
        return (
            "Government Polytechnic College, Coimbatore.\n"
            "Please check the official college website for "
            "the latest address."
        )

    # Contact
    if "contact" in question or "phone" in question:
        return (
            "Please visit the official college website "
            "for the current contact details."
        )

    # Goodbye
    if question in ["bye", "goodbye", "see you"]:
        return "Thank you for visiting our college chatbot. Have a nice day!"

    return (
        "Sorry! I don't understand your question.\n"
        "Ask about departments, courses, subjects, practicals, "
        "jobs, admission, fees, address or contact."
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")

    reply = chatbot_reply(message)

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)
