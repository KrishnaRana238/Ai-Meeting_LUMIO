import os
import requests
from django.conf import settings

try:
    from groq import Groq
    GROQ_CLIENT_AVAILABLE = True
except ImportError:
    GROQ_CLIENT_AVAILABLE = False

class AISummarizer:
    @staticmethod
    def summarize(transcript, prompt, provider='groq'):
        if provider == 'groq':
            return AISummarizer._groq(transcript, prompt)
        elif provider == 'openrouter':
            return AISummarizer._openrouter(transcript, prompt)
        elif provider == 'cohere':
            return AISummarizer._cohere(transcript, prompt)
        elif provider == 'mistral':
            return AISummarizer._mistral(transcript, prompt)
        elif provider == 'together':
            return AISummarizer._together(transcript, prompt)
        elif provider == 'fireworks':
            return AISummarizer._fireworks(transcript, prompt)
        else:
            return {'error': 'Unknown provider'}

    @staticmethod
    def _groq(transcript, prompt):
        # Use groq python client if available
        if GROQ_CLIENT_AVAILABLE:
            client = Groq(api_key=settings.GROQ_API_KEY)
            refined_prompt = (
                f"Summarize the following meeting transcript in 5 concise bullet points. "
                f"Focus only on decisions, action items, deadlines, and responsibilities. Omit general discussion and filler.\nInstruction: {prompt}"
            )
            completion = client.chat.completions.create(
                model="deepseek-r1-distill-llama-70b",
                messages=[
                    {"role": "system", "content": refined_prompt},
                    {"role": "user", "content": transcript}
                ],
                temperature=0.3,
                max_completion_tokens=4096,
                top_p=0.95,
                stream=False,
                stop=None
            )
            # Collect the full response
            content = ""
            if hasattr(completion, 'choices') and completion.choices:
                for choice in completion.choices:
                    if hasattr(choice, 'message') and hasattr(choice.message, 'content'):
                        content += choice.message.content
            return {"choices": [{"message": {"content": content}}]}
        # Fallback to HTTP API if client not available
        url = 'https://api.groq.com/openai/v1/chat/completions'
        headers = {
            'Authorization': f'Bearer {settings.GROQ_API_KEY}',
            'Content-Type': 'application/json'
        }
        refined_prompt = (
            f"Summarize the following meeting transcript in 5 concise bullet points. "
            f"Focus only on decisions, action items, deadlines, and responsibilities. Omit general discussion and filler.\nInstruction: {prompt}"
        )
        data = {
            'model': 'deepseek-r1-distill-llama-70b',
            'messages': [
                {'role': 'system', 'content': refined_prompt},
                {'role': 'user', 'content': transcript}
            ],
            'temperature': 0.3,
            'max_tokens': 4096,
            'top_p': 0.95,
            'stream': False
        }
        response = requests.post(url, headers=headers, json=data)
        if response.ok:
            return response.json()
        return {'error': response.text}

    @staticmethod
    def _openrouter(transcript, prompt):
        # Example OpenRouter API call
        url = 'https://openrouter.ai/api/v1/chat/completions'
        headers = {
            'Authorization': f'Bearer {settings.OPENROUTER_API_KEY}',
            'Content-Type': 'application/json'
        }
        data = {
            'model': 'openai/gpt-3.5-turbo',
            'messages': [
                {'role': 'system', 'content': prompt},
                {'role': 'user', 'content': transcript}
            ]
        }
        response = requests.post(url, headers=headers, json=data)
        if response.ok:
            return response.json()
        return {'error': response.text}

    @staticmethod
    def _cohere(transcript, prompt):
        # Example Cohere API call
        url = 'https://api.cohere.ai/v1/chat'
        headers = {
            'Authorization': f'Bearer {settings.COHERE_API_KEY}',
            'Content-Type': 'application/json'
        }
        data = {
            'message': f'{prompt}\n{transcript}',
            'model': 'command-r-plus'
        }
        response = requests.post(url, headers=headers, json=data)
        if response.ok:
            return response.json()
        return {'error': response.text}

    @staticmethod
    def _mistral(transcript, prompt):
        # Example Mistral API call
        url = 'https://api.mistral.ai/v1/chat/completions'
        headers = {
            'Authorization': f'Bearer {settings.MISTRAL_API_KEY}',
            'Content-Type': 'application/json'
        }
        data = {
            'model': 'mistral-medium',
            'messages': [
                {'role': 'system', 'content': prompt},
                {'role': 'user', 'content': transcript}
            ]
        }
        response = requests.post(url, headers=headers, json=data)
        if response.ok:
            return response.json()
        return {'error': response.text}

    @staticmethod
    def _together(transcript, prompt):
        # Example Together API call
        url = 'https://api.together.xyz/v1/chat/completions'
        headers = {
            'Authorization': f'Bearer {settings.TOGETHER_API_KEY}',
            'Content-Type': 'application/json'
        }
        data = {
            'model': 'togethercomputer/llama-2-70b-chat',
            'messages': [
                {'role': 'system', 'content': prompt},
                {'role': 'user', 'content': transcript}
            ]
        }
        response = requests.post(url, headers=headers, json=data)
        if response.ok:
            return response.json()
        return {'error': response.text}

    @staticmethod
    def _fireworks(transcript, prompt):
        url = 'https://api.fireworks.ai/inference/v1/chat/completions'
        headers = {
            'Authorization': f'Bearer {settings.FIREWORKS_API_KEY}',
            'Content-Type': 'application/json'
        }
        data = {
            'model': 'accounts/fireworks/models/firefunction-v1',
            'messages': [
                {'role': 'system', 'content': prompt},
                {'role': 'user', 'content': transcript}
            ]
        }
        response = requests.post(url, headers=headers, json=data)
        if response.ok:
            return response.json()
        return {'error': response.text}
