from celery import Celery

celery_app = Celery("worker", broker="amqp://guest@queue//")

celery_app.conf.task_routes = {
    "app.worker.test_celery": "main-queue",
    "app.worker.send_telegram_message": "main-queue",
    "app.worker.send_survey_in_telegram": "main-queue",
    "app.worker.send_surveys_by_schedule": "main-queue",
}

celery_app.conf.beat_schedule = {
    "send-out-surveys": {
        "task": "app.worker.send_surveys_by_schedule",
        "schedule": 300.0,
    },
}
