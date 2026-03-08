# AI Resume Role Recommender

## Overview
This project is a Streamlit-based AI chatbot that allows a user to upload a resume in PDF format and receive job or internship recommendations based on their experience. 
The application extracts text from the uploaded resume and uses the Gemini API to analyze the content. 
It then suggests best-fit roles, explains why those roles match the candidate’s background, identifies strengths, and highlights areas for improvement. 
The app also includes a chat feature so users can ask follow-up questions about their resume.

## Model Name & Source
- Model: Gemini 2.5 Flash
- Source: Google Gemini API

## Rationale for Selection
I selected Gemini 2.5 Flash because it is fast, effective for text-based tasks, and well-suited for conversational AI applications. 
Since this project involves analyzing resume text and generating structured recommendations, the model provides a good balance of speed, clarity, and response quality. 
It also integrates well with Python and Streamlit through Google’s API.

## API Usage
This project uses the Google Gemini API through the Google GenAI SDK for Python. 
The API key is stored in a `.env` file for security and loaded into the Streamlit app using `python-dotenv`. 
When a resume is uploaded, the app extracts its text and sends that content to the Gemini model with a prompt asking for job recommendations and resume feedback. 
The model’s output is then shown in the Streamlit interface.

## AGILE Process Used
This project was developed using a simple AGILE approach. 
I first identified the user story: as a user, I want to upload my resume and receive AI-based job recommendations. 
I then built the app in small steps: file upload, PDF text extraction, Gemini integration, recommendation generation, and follow-up chat. 
After each step, I tested the app and refined the prompts to improve clarity and usefulness. 
This iterative process helped me manage the project efficiently and improve the application over time.

## Responsible AI Reflection
This application uses AI to recommend jobs based on resume content, but it should be used carefully. 
A resume does not fully represent a person’s abilities, potential, or interests, so the model’s recommendations may be incomplete or biased by the wording of the document. 
AI systems can also overgeneralize or make assumptions if prompts are not carefully constrained. 
To support responsible AI use, this chatbot is instructed to rely only on information explicitly written in the uploaded resume and not invent missing skills or experiences. 
Even with these safeguards, users should view the recommendations as guidance rather than final decisions and combine them with personal judgment and human feedback.