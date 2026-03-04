from django.shortcuts import render
from django.views import View
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from celery.result import AsyncResult
from django_celery_results.models import TaskResult
from datetime import datetime, timedelta


class MonitorView(View):
    """
    Vista para renderizar la interfaz de monitoreo de tareas.
    """

    def get(self, request):
        """
        Renderiza el template del monitor.

        Argumentos:
            request: Objeto request de Django

        Returns:
            HttpResponse: Página HTML del monitor
        """
        return render(request, 'inventory/monitor.html')


class TaskMonitorAPIView(APIView):
    """
    API para obtener todas las tareas activas y completadas.
    """
    permission_classes = [AllowAny]

    def get(self, request):
        """
        Retorna el estado de todas las tareas.

        Returns:
            Response: JSON con tareas activas, completadas e historial
        """
        try:
            # Obtener tareas recientes de la BD (últimas 24 horas)
            cutoff_time = datetime.now() - timedelta(hours=24)

            # Intentar obtener desde django-celery-results si está disponible
            try:
                recent_tasks = TaskResult.objects.filter(
                    date_done__gte=cutoff_time
                ).order_by('-date_done')[:20]

                active_tasks = []
                completed_tasks = []
                history = []

                for task in recent_tasks:
                    task_data = {
                        'task_id': task.task_id,
                        'state': task.status,
                        'started_at': task.date_created.isoformat() if task.date_created else None,
                        'completed_at': task.date_done.isoformat() if task.date_done else None,
                    }

                    # Intentar parsear result
                    if task.result:
                        try:
                            import json
                            result = json.loads(task.result) if isinstance(task.result, str) else task.result
                            task_data.update({
                                'material_code': result.get('material', 'N/A'),
                                'total_products': result.get('total_productos', 0),
                                'duration': result.get('tiempo_segundos', 0),
                            })
                        except:
                            pass

                    # Clasificar por estado
                    if task.status in ['PROGRESS', 'PENDING', 'STARTED']:
                        active_tasks.append(task_data)
                    elif task.status == 'SUCCESS':
                        completed_tasks.append(task_data)

                    history.append(task_data)

            except Exception as e:
                # Si django-celery-results no está instalado, retornar vacío
                active_tasks = []
                completed_tasks = []
                history = []

            return Response({
                'active_tasks': active_tasks,
                'recent_completed': completed_tasks[:5],
                'history': history[:10],
            })

        except Exception as e:
            return Response({
                'error': str(e),
                'active_tasks': [],
                'recent_completed': [],
                'history': [],
            }, status=500)


class TaskStatusView(APIView):
    """
    Endpoint para consultar el estado de una tarea asíncrona de Celery.
    """

    def get(self, request, task_id):
        """
        Args:
            request: Objeto request de Django
            task_id (str): ID de la tarea Celery

        Returns:
            Response: Estado, progreso y resultados de la tarea
        """
        task = AsyncResult(task_id)

        response_data = {
            "task_id": task_id,
            "state": task.state,           # PENDING, PROGRESS, SUCCESS, FAILURE
            "info": task.info or {}        # info puede contener progreso o datos extra
        }

        return Response(response_data)