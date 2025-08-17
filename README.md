# AI-Powered Meeting Notes Summarizer and Sharer

This Django project allows users to upload meeting transcripts, input custom prompts, generate AI-powered summaries, edit them, and share via email.

## Features
- Upload meeting transcripts
- Enter custom summarization instructions
- Generate summaries using AI (Groq, OpenAI, etc.)
- Edit generated summaries
- Share summaries via email

## Setup
1. Install dependencies:
   ```bash
   pip install django
   ```
2. Run migrations:
   ```bash
   python manage.py migrate
   ```
3. Start the server:
   ```bash
   python manage.py runserver
   ```

## Next Steps
- Integrate AI summarization API
- Implement frontend forms
- Add email sending functionality
