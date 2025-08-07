from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Resume
import json

app = Flask(__name__)
CORS(app)

engine = create_engine('sqlite:///resumes.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

@app.route('/resumes', methods=['POST'])
def create_resume():
    data = request.json
    session = Session()
    new_resume = Resume(
        name=data.get('name'),
        email=data.get('email'),
        phone=data.get('phone'),
        summary=data.get('summary'),
        experience=json.dumps(data.get('experience', [])),
        education=json.dumps(data.get('education', [])),
        skills=json.dumps(data.get('skills', []))
    )
    session.add(new_resume)
    session.commit()

    resume_id = new_resume.id
    session.close()
    return jsonify({'message': 'Resume created', 'id': resume_id}), 201

@app.route('/resumes', methods=['GET'])
def get_resumes():
    session = Session()
    resumes = session.query(Resume).all()
    result = []
    for r in resumes:
        result.append({
            'id': r.id,
            'name': r.name,
            'email': r.email,
            'phone': r.phone,
            'summary': r.summary,
            'experience': json.loads(r.experience),
            'education': json.loads(r.education),
            'skills': json.loads(r.skills)
        })
    session.close()
    return jsonify(result)

@app.route('/resumes/<int:resume_id>', methods=['GET'])
def get_resume(resume_id):
    session = Session()
    resume = session.query(Resume).get(resume_id)
    if resume is None:
        return jsonify({'message': 'Resume not found'}), 404
    result = {
        'id': resume.id,
        'name': resume.name,
        'email': resume.email,
        'phone': resume.phone,
        'summary': resume.summary,
        'experience': json.loads(resume.experience),
        'education': json.loads(resume.education),
        'skills': json.loads(resume.skills)
    }
    session.close()
    return jsonify(result)

@app.route('/resumes/<int:resume_id>/template', methods=['GET'])
def get_resume_template(resume_id):
    session = Session()
    resume = session.query(Resume).get(resume_id)

    if resume is None:
        return jsonify({'message': 'Resume not found'}), 404
    
    print(f"--- Debugging: Template for Resume ID: {resume_id} ---")
    print(f"Raw Experience from DB: {resume.experience}")
    print(f"Raw Education from DB: {resume.education}")
    print(f"Raw Skills from DB: {resume.skills}")

    experience_data = json.loads(resume.experience)
    education_data = json.loads(resume.education)
    skills_data = json.loads(resume.skills)
    
    print(f"Parsed Experience: {experience_data}")
    print(f"Parsed Education: {education_data}")
    print(f"Parsed Skills: {skills_data}")
    #  --- DEBUG PRINTS END HERE ---

    return render_template(
        'resume_template.html', 
        resume=resume,
        experience_data=experience_data, 
        education_data=education_data, 
        skills_data=skills_data
    )
if __name__ == '__main__':
    app.run(debug=True)