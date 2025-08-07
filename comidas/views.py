from django.shortcuts import render
from .models import Comida, ImagenComida, Ingrediente
from django.http import JsonResponse
from groq import Groq
from django.conf import settings
import json
from django.views.decorators.csrf import csrf_exempt
import logging

# Create your views here.
def home (request):
    return render(request, 'home.html')

def comidas (request):
    comidas = Comida.objects.all()
    imagenes = ImagenComida.objects.all()
    return render(request, 'comidas.html', {'comidas': comidas, 'imagenes': imagenes})


logger = logging.getLogger(__name__)

@csrf_exempt 
def chatbot_view(request):
    if request.method == "POST":
        try:
            logger.info(f"Solicitud recibida: {request.body}")
            
            data = json.loads(request.body)
            user_question = data.get("question", "")
            
            if not user_question:
                return JsonResponse({"error": "Pregunta vacía"}, status=400)

            comidas = Comida.objects.all()
            comidas_context = "\n".join(
                [f"{c.nombre}: {c.descripcion}, Precio: ${c.precio}" for c in comidas]
            )

            prompt = f"""Eres un asistente de restaurante. Responde solo sobre el menú:
            
            Menú disponible:
            {comidas_context}
            
            Pregunta: {user_question}"""
            
            logger.info(f"Prompt enviado a Groq: {prompt}")

            client = Groq(api_key=settings.GROQ_API_KEY)
            
            response = client.chat.completions.create(
                messages=[
                    {"role": "system", "content": "Eres un asistente de restaurante."},
                    {"role": "user", "content": prompt}
                ],
                model="llama3-8b-8192",
                temperature=0.7
            )
            
            answer = response.choices[0].message.content
            logger.info(f"Respuesta de Groq: {answer}")
            
            return JsonResponse({"answer": answer})
            
        except json.JSONDecodeError:
            logger.error("Error decodificando JSON")
            return JsonResponse({"error": "Formato de datos incorrecto"}, status=400)
        except Exception as e:
            logger.error(f"Error en la vista: {str(e)}")
            return JsonResponse({"error": f"Error del servidor: {str(e)}"}, status=500)

    return JsonResponse({"error": "Método no permitido"}, status=405)