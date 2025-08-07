from flask import Flask, request, jsonify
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
    session.close()
    return jsonify({'message': 'Resume created'}), 201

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

if __name__ == '__main__':
    app.run(debug=True)