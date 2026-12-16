from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render
from django.views import View

from .models import Task


class TaskView(View):
    def get(self, request: HttpRequest):
        status = request.GET.get("status")
        query = Task.objects.all()

        if status != None:
            query = query.filter(status=status)

        tasks = query.order_by("deadline", "id")

        context = {"tasks": tasks, "current_status": status}

        if request.headers.get("HX-Request") == "true":
            return render(request, "todo/partials/task_list.html", context)

        return render(request, "todo/index.html", context)

    def post(self, request: HttpRequest):
        name = request.POST.get("name")
        description = request.POST.get("description")
        deadline = request.POST.get("deadline")

        Task.objects.create(
            name=name, description=description, deadline=deadline, status="PENDING"
        )

        response = HttpResponse()
        response.headers["HX-Refresh"] = "true"

        return response


class TaskDetailView(View):
    def get(self, request: HttpRequest, id: int):
        """
        Get the details of a specific task
        """
        task = self._get_task(id)

        return task

    def put(self, request: HttpRequest, id: int):
        return self._update_task(request, id)

    def patch(self, request: HttpRequest, id: int):
        return self._update_task(request, id)

    def delete(self, request: HttpRequest, id: int):
        task = self._get_task(id)

        task.delete()

        response = HttpResponse()
        response.headers["HX-Refresh"] = "true"

        return response

    def _get_task(self, id: int):
        try:
            task = Task.objects.get(pk=id)
        except:
            raise Http404()

        return task

    def _update_task(self, request: HttpRequest, id: int):
        task = self._get_task(id)

        task.status = request.POST.get(
            "status", "PENDING" if task.status == "DONE" else "DONE"
        )

        task.save()

        return render(request, "todo/partials/task_item.html", {"task": task})
