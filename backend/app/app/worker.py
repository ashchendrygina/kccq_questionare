"""
Worker процесс системы, который обрабатывает регулярные задачи.
"""
import asyncio
from datetime import datetime
import functools
from app.core.celery_app import celery_app
import telegram
from app import crud
from app.db.session import SessionLocal
from app.core.config import settings


TELEGRAM_TOKEN = settings.TELEGRAM_BOT_TOKEN
WEB_APP_URL = settings.TELEGRAM_WEB_APP_URL
SURVEY_PERIOD = settings.SURVEY_PERIOD


def sync(f):
    @functools.wraps(f)
    def wrapper(*args, **kwargs):
        return asyncio.get_event_loop().run_until_complete(f(*args, **kwargs))

    return wrapper


@celery_app.task(acks_late=True)
def test_celery(word: str) -> str:
    return f"test task return {word}"


@celery_app.task(acks_late=True)
@sync
async def send_telegram_message(user_id: str, text: str) -> None:
    bot = telegram.Bot(TELEGRAM_TOKEN)
    async with bot:
        await bot.sendMessage(chat_id=user_id, text=text)


@celery_app.task(acks_late=True)
@sync
async def send_survey_in_telegram(
    user_id: str,
    access_token: str,
    language: str,
) -> None:
    bot = telegram.Bot(TELEGRAM_TOKEN)
    message_text = "Take the survey" if language == "EN" else "Пройдите опрос"
    button_text = "Start survey" if language == "EN" else "Начать опрос"
    async with bot:
        # Message with an inline button to start the survey
        await bot.sendMessage(
            chat_id=user_id,
            text=message_text,
            reply_markup=telegram.InlineKeyboardMarkup(
                [
                    [
                        telegram.InlineKeyboardButton(
                            text=button_text,
                            web_app=telegram.WebAppInfo(
                                url=f"{WEB_APP_URL}/?token={access_token}"
                            ),
                        )
                    ]
                ]
            ),
        )


@celery_app.task(acks_late=True)
@sync
async def send_surveys_by_schedule() -> None:
    """
    Every patient has a time of the last survey.
    If the time delta between now and the last survey is more than SURVEY_PERIOD,
    send the survey to the patient.
    """
    print("send_surveys_by_schedule")
    db = SessionLocal()
    patients_count = crud.patient.count(db=db)
    # Use pagination to avoid loading all patients into memory
    # Get 100 patients at a time
    for i in range(0, patients_count, 100):
        patients = crud.patient.get_multi(db=db, skip=i, limit=100)
        for patient in patients:
            print(patient)
            print(patient.telegram_id)
            print(patient.survey_access_code)
            print(patient.last_survey_time)
            if patient.telegram_id is None:
                # If the patient has no telegram id, we can't send them the survey
                pass
            elif patient.survey_access_code is not None:
                # If the patient has a survey access code, we don't need to send them the survey
                pass
            elif patient.last_survey_time is None:
                # If the patient has no last survey time, we still wait
                # them to fill the initial survey
                pass
            else:
                # If the patient has a last survey time, check if it's time to send the survey
                if (
                    datetime.now() - patient.last_survey_time
                ).total_seconds() > SURVEY_PERIOD:
                    patient = crud.patient.generate_access_token(
                        db=db,
                        id=patient.id,
                    )
                    if (
                        patient is not None
                        and patient.telegram_id is not None
                        and patient.survey_access_code is not None
                    ):
                        celery_app.send_task(
                            "app.worker.send_survey_in_telegram",
                            args=[
                                patient.telegram_id,
                                patient.survey_access_code,
                                patient.language.value,
                            ],
                        )
