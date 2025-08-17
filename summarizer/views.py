from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.core.mail import send_mail
from django.conf import settings
import json
from .ai_utils import AISummarizer
from .models import Transcript, Summary, EmailLog

@csrf_exempt
def summarize_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            transcript_text = data.get('transcript', '')
            prompt = data.get('prompt', '')
            provider = data.get('provider', 'groq')
            transcript_obj = Transcript.objects.create(text=transcript_text)
            # Force the prompt to instruct the AI to return ONLY bullet points, no explanation or extra text
            forced_prompt = (
                f"Summarize the following meeting transcript in exactly 5 concise bullet points. Only include decisions, action items, responsibilities, and deadlines. Omit all general discussion and filler. Return ONLY the bullet points, no explanation or extra text.\nInstruction: {prompt}"
            )
            result = AISummarizer.summarize(transcript_text, forced_prompt, provider)
            summary_text = result.get('choices', [{}])[0].get('message', {}).get('content', '') or result.get('text', '') or result.get('reply', '')
            if not summary_text:
                return JsonResponse({'summary': '', 'error': 'No summary returned from AI provider.'})
            summary_obj = Summary.objects.create(transcript=transcript_obj, prompt=forced_prompt, summary_text=summary_text, provider=provider)
            return JsonResponse({'summary': summary_text})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Only POST allowed'}, status=405)


@csrf_exempt
def send_email_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            emails = [e.strip() for e in data.get('emails', '').split(',') if e.strip()]
            summary = data.get('summary', '')
            summary_id = data.get('summary_id')
            send_mail(
                subject='Meeting Summary',
                message=summary,
                from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@example.com'),
                recipient_list=emails,
                fail_silently=False,
            )
            if summary_id:
                try:
                    summary_obj = Summary.objects.get(id=summary_id)
                    EmailLog.objects.create(summary=summary_obj, recipients=','.join(emails))
                except Summary.DoesNotExist:
                    pass
            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Only POST allowed'}, status=405)


def home(request):
    return render(request, 'summarizer/home.html')
