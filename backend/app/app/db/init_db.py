from sqlalchemy.orm import Session

from app import crud, schemas
from app.core.config import settings
from app.db import base  # noqa: F401


def init_db(db: Session) -> None:
    # Tables should be created with Alembic migrations
    # But if you don't want to use migrations, create
    # the tables un-commenting the next line
    # Base.metadata.create_all(bind=engine)

    user = crud.user.get_by_email(db, email=settings.FIRST_SUPERUSER)
    if not user:
        user_in = schemas.UserCreate(
            email=settings.FIRST_SUPERUSER,
            full_name="Superuser",
            password=settings.FIRST_SUPERUSER_PASSWORD,
            is_superuser=True,
        )
        user = crud.user.create(db, obj_in=user_in)  # noqa: F841

    # Check if survey questions are already created
    survey_questions = crud.survey_question.get_multi(db)
    if survey_questions:
        return
    # create survey questions
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=1,
            text="Насколько симптомы сердечной недостаточности (одышка, утомляемость или отеки) ограничивали вас в самостоятельном одевании за последние 2 недели?",
            text_en="How much have your heart failure symptoms (shortness of breath, fatigue or swelling) limited you in dressing yourself over the last 2 weeks?",
            exported_column_name="1",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Крайне сильно", text_en="Extremely"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Достаточно сильно", text_en="Quite a bit"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Умеренно", text_en="Moderately"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="Немного", text_en="Slightly"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Вообще не ограничивали", text_en="Not at all"
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=2,
            text="Насколько симптомы сердечной недостаточности (одышка, утомляемость или отеки) ограничивали вас в принятии ванны или душа за последние 2 недели?",
            text_en="How much have your heart failure symptoms (shortness of breath, fatigue or swelling) limited you in bathing or showering yourself over the last 2 weeks?",
            exported_column_name="2",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Крайне сильно", text_en="Extremely"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Достаточно сильно", text_en="Quite a bit"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Умеренно", text_en="Moderately"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="Немного", text_en="Slightly"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Вообще не ограничивали", text_en="Not at all"
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=3,
            text="Насколько симптомы сердечной недостаточности (одышка, утомляемость или отеки) ограничивали вас в прогулке на 1 квартал по ровной местности за последние 2 недели?",
            text_en="How much have your heart failure symptoms (shortness of breath, fatigue or swelling) limited you in walking 1 block on level ground over the last 2 weeks?",
            exported_column_name="3",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Крайне сильно", text_en="Extremely"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Достаточно сильно", text_en="Quite a bit"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Умеренно", text_en="Moderately"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="Немного", text_en="Slightly"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Вообще не ограничивали", text_en="Not at all"
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=4,
            text="Насколько симптомы сердечной недостаточности (одышка, утомляемость или отеки) ограничивали вас в работе в саду, по дому или ходьбе за продуктами за последние 2 недели?",
            text_en="How much have your heart failure symptoms (shortness of breath, fatigue or swelling) limited you in doing yard work, housework or shopping over the last 2 weeks?",
            exported_column_name="4",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Крайне сильно", text_en="Extremely"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Достаточно сильно", text_en="Quite a bit"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Умеренно", text_en="Moderately"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="Немного", text_en="Slightly"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Вообще не ограничивали", text_en="Not at all"
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=5,
            text="Насколько симптомы сердечной недостаточности (одышка, утомляемость или отеки) ограничивали вас в подъёме по лестнице на 1 пролёт без остановки за последние 2 недели?",
            text_en="How much have your heart failure symptoms (shortness of breath, fatigue or swelling) limited you from climbing 1 flight of stairs without stopping over the last 2 weeks?",
            exported_column_name="5",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Крайне сильно", text_en="Extremely"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Достаточно сильно", text_en="Quite a bit"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Умеренно", text_en="Moderately"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="Немного", text_en="Slightly"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Вообще не ограничивали", text_en="Not at all"
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=6,
            text="Насколько симптомы сердечной недостаточности (одышка, утомляемость или отеки) ограничивали вас в быстрой ходьбе или беге за последние 2 недели? (Как если бы вы опаздывали на автобус)",
            text_en="How much have your heart failure symptoms (shortness of breath, fatigue or swelling) limited you from hurrying or jogging over the last 2 weeks? (As if to catch a bus)",
            exported_column_name="6",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Крайне сильно", text_en="Extremely"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Достаточно сильно", text_en="Quite a bit"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Умеренно", text_en="Moderately"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="Немного", text_en="Slightly"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Вообще не ограничивали", text_en="Not at all"
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=7,
            text="По сравнению с двумя неделями ранее, изменились ли Ваши симптомы сердечной недостаточности (одышка, утомляемость или отеки)?",
            text_en="Compared to 2 weeks ago, have your heart failure symptoms (shortness of breath, fatigue or swelling) changed?",
            exported_column_name="7",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Симптомы стали намного хуже", text_en="Much worse"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2,
                    text="Симптомы стали несколько хуже",
                    text_en="Somewhat worse",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Симптомы не изменились", text_en="About the same"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4,
                    text="Симптомы стали несколько лучше",
                    text_en="Somewhat better",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Симптомы стали намного лучше", text_en="Much better"
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=8,
            text="За последние 2 недели как часто у Вас были отеки ступней, лодыжек или ног по утрам?",
            text_en="Over the past 2 weeks, how many times did you have swelling in your feet, ankles or legs when you woke up in the morning?",
            exported_column_name="8",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Каждое утро", text_en="Every morning"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2,
                    text="3 или более раза в неделю, но не каждый день",
                    text_en="3 or more times per week, but not every day",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="1–2 раза в неделю", text_en="1-2 times per week"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4,
                    text="Меньше 1 раза в неделю",
                    text_en="Less than once a week",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5,
                    text="Вообще не было за последние 2 недели",
                    text_en="Never over the past 2 weeks",
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=9,
            text="За последние 2 недели, как сильно Вас беспокоили отеки ступней, голеней или ног по утрам?",
            text_en="Over the past 2 weeks, how much did swelling in your feet, ankles or legs bother you when you woke up in the morning?",
            exported_column_name="9",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Крайне сильно", text_en="Extremely"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Значительно беспокоили", text_en="Quite a bit"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Умеренно беспокоили", text_en="Moderately"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="Немного беспокоили", text_en="Slightly"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Вообще не беспокоило", text_en="Not at all"
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=10,
            text="За последние 2 недели, сколько раз утомляемость ограничивала Вашу активность?",
            text_en="Over the past 2 weeks, on average, how many times has fatigue limited your ability to do what you wanted?",
            exported_column_name="10",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Всё время", text_en="All of the time"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2,
                    text="Несколько раз в день",
                    text_en="Several times per day",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3,
                    text="Как минимум раз в день",
                    text_en="At least once per day",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4,
                    text="3 или более раза в неделю, но не каждый день",
                    text_en="3 or more times per week, but not every day",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="1–2 раза в неделю", text_en="1-2 times per week"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=6,
                    text="Менее 1 раза в неделю",
                    text_en="Less than once a week",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=7,
                    text="Никогда не было за последние 2 недели",
                    text_en="Never over the past 2 weeks",
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=11,
            text="За последние 2 недели, как сильно Вас беспокоила утомляемость?",
            text_en="Over the past 2 weeks, how much has fatigue bothered you?",
            exported_column_name="11",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Крайне сильно", text_en="Extremely"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Значительно беспокоила", text_en="Quite a bit"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Умеренно беспокоила", text_en="Moderately"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="Немного беспокоила", text_en="Slightly"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Вообще не беспокоила", text_en="Not at all"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=6,
                    text="У меня не было утомляемости",
                    text_en="I did not have fatigue",
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=12,
            text="За последние 2 недели, как часто одышка ограничивала Вашу активность?",
            text_en="Over the past 2 weeks, on average, how many times has shortness of breath limited your ability to do what you wanted?",
            exported_column_name="12",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Всё время", text_en="All of the time"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2,
                    text="Несколько раз в день",
                    text_en="Several times per day",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3,
                    text="Как минимум раз в день",
                    text_en="At least once per day",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4,
                    text="3 или более раза в неделю, но не каждый день",
                    text_en="3 or more times per week, but not every day",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="1–2 раза в неделю", text_en="1-2 times per week"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=6,
                    text="Менее 1 раза в неделю",
                    text_en="Less than once a week",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=7,
                    text="Никогда не было за последние 2 недели",
                    text_en="Never over the past 2 weeks",
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=13,
            text="За последние 2 недели, насколько сильно Вас беспокоила одышка?",
            text_en="Over the past 2 weeks, how much has shortness of breath bothered you?",
            exported_column_name="13",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Крайне сильно", text_en="Extremely"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Значительно беспокоила", text_en="Quite a bit"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Умеренно беспокоила", text_en="Moderately"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="Немного беспокоила", text_en="Slightly"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Вообще не беспокоила", text_en="Not at all"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=6,
                    text="У меня не было одышки",
                    text_en="I did not have shortness of breath",
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=14,
            text="За последние 2 недели, как часто Вы вынуждены были спать сидя в кресле или как минимум на трех подушках из-за одышки?",
            text_en="Over the past 2 weeks, on average, how many times have you been forced to sleep sitting up in a chair or with at least 3 pillows to prop you up because of shortness of breath?",
            exported_column_name="14",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Каждую ночь", text_en="Every night"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2,
                    text="3 или более раза в неделю, но не каждый день",
                    text_en="3 or more times per week, but not every day",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="1–2 раза в неделю", text_en="1-2 times per week"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4,
                    text="Менее 1 раза в неделю",
                    text_en="Less than once a week",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5,
                    text="Никогда за последние 2 недели",
                    text_en="Never over the past 2 weeks",
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=15,
            text="Симптомы сердечной недостаточности могут нарастать. Насколько Вы уверены в том, что Вы знаете, что делать или кому звонить, если сердечная недостаточность станет ухудшаться?",
            text_en="Heart failure symptoms can get worse. How confident are you that you know what to do or who to call if your heart failure gets worse?",
            exported_column_name="15",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Вообще не уверен", text_en="Not at all confident"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Не очень уверен", text_en="Not very confident"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Немного уверен", text_en="Somewhat confident"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="В основном уверен", text_en="Mostly confident"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Полностью уверен", text_en="Completely confident"
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=16,
            text="Насколько хорошо Вы понимаете, как Вы можете сделать, чтобы предупредить ухудшение Ваших симптомов сердечной недостаточности? (например, регулярный контроль массы тела, прием пищи с малым количеством соли и т.д.).",
            text_en="How well do you understand what you can do to prevent your heart failure symptoms from getting worse? (e.g. regular weight checks, low salt diet, etc.)",
            exported_column_name="16",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Вообще не понимаю", text_en="Not at all"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Не очень понимаю", text_en="Not very well"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Немного понимаю", text_en="Somewhat well"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="В основном понимаю", text_en="Mostly well"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Полностью понимаю", text_en="Completely well"
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=17,
            text="За последние 2 недели, как сильно симптомы сердечной недостаточности ограничивали Ваше наслаждение жизнью?",
            text_en="Over the past 2 weeks, how much have your heart failure symptoms limited your enjoyment of life?",
            exported_column_name="17",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Крайне сильно", text_en="Extremely"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Достаточно сильно", text_en="Quite a bit"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Умеренно", text_en="Moderately"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="Немного", text_en="Slightly"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Вообще не ограничивала", text_en="Not at all"
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=18,
            text="Были бы Вы удовлетворены если бы Вам пришлось провести остаток жизни с симптомами сердечной недостаточности так, как это происходит сейчас?",
            text_en="If you had to spend the rest of your life with your heart failure the way it is right now, how would you feel about this?",
            exported_column_name="18",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1,
                    text="Вообще не удовлетворён",
                    text_en="Not at all satisfied",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2,
                    text="Значительно не удовлетворён",
                    text_en="Mostly dissatisfied",
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Немного удовлетворён", text_en="Somewhat satisfied"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="В основном удовлетворён", text_en="Mostly satisfied"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5,
                    text="Полностью удовлетворён",
                    text_en="Completely satisfied",
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=19,
            text="За последние 2 недели, как часто Вы испытывали разочарование или впадали в уныние в связи с сердечной недостаточностью?",
            text_en="Over the past 2 weeks, how often have you felt discouraged or downhearted about your heart failure?",
            exported_column_name="19",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Всё время", text_en="All of the time"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Большую часть времени", text_en="Most of the time"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Иногда", text_en="Sometimes"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="Редко", text_en="Rarely"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Никогда", text_en="Never"
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=20,
            text="Как сильно сердечная недостаточность ограничивала ваши хобби, отдых и развлечения за последние 2 недели?",
            text_en="How much has your heart failure limited your hobbies, recreation and entertainment over the past 2 weeks?",
            exported_column_name="20",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Крайне сильно", text_en="Extremely"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Достаточно сильно", text_en="Quite a bit"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Умеренно", text_en="Moderately"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="Немного", text_en="Slightly"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Вообще не ограничивала", text_en="Not at all"
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=21,
            text="Как сильно сердечная недостаточность ограничивала вашу работу и домашние дела за последние 2 недели?",
            text_en="How much has your heart failure limited your work and household chores over the past 2 weeks?",
            exported_column_name="21",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Крайне сильно", text_en="Extremely"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Достаточно сильно", text_en="Quite a bit"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Умеренно", text_en="Moderately"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="Немного", text_en="Slightly"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Вообще не ограничивала", text_en="Not at all"
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=22,
            text="Как сердечная недостаточность ограничивала вас в посещении семьи или друзей вне дома за последние 2 недели?",
            text_en="How much has your heart failure limited your ability to visit family or friends out of your home over the past 2 weeks?",
            exported_column_name="22",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Крайне сильно", text_en="Extremely"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Достаточно сильно", text_en="Quite a bit"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Умеренно", text_en="Moderately"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="Немного", text_en="Slightly"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Вообще не ограничивала", text_en="Not at all"
                ),
            ],
        ),
    )
    crud.survey_question.create(
        db,
        obj_in=schemas.SurveyQuestionCreate(
            position=23,
            text="Как сердечная недостаточность ограничивала ваши близкие отношения с любимыми за последние 2 недели?",
            text_en="How much has your heart failure limited your close relationships with loved ones over the past 2 weeks?",
            exported_column_name="23",
            options=[
                schemas.SurveyQuestionOptionCreate(
                    value=1, text="Крайне сильно", text_en="Extremely"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=2, text="Достаточно сильно", text_en="Quite a bit"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=3, text="Умеренно", text_en="Moderately"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=4, text="Немного", text_en="Slightly"
                ),
                schemas.SurveyQuestionOptionCreate(
                    value=5, text="Вообще не ограничивала", text_en="Not at all"
                ),
            ],
        ),
    )

    # Create survey domains
    crud.survey_domain.create(
        db,
        obj_in=schemas.SurveyDomainCreate(
            name="Физические ограничения",
            name_en="Physical limitations",
            questions=[1, 2, 3, 4, 5, 6],
        ),
    )
    crud.survey_domain.create(
        db,
        obj_in=schemas.SurveyDomainCreate(
            name="Частота симптомов",
            name_en="Symptom frequency",
            questions=[8, 10, 12, 14],
        ),
    )
    crud.survey_domain.create(
        db,
        obj_in=schemas.SurveyDomainCreate(
            name="Тяжесть симптомов",
            name_en="Symptom burden",
            questions=[9, 11, 13],
        ),
    )
    crud.survey_domain.create(
        db,
        obj_in=schemas.SurveyDomainCreate(
            name="Изменение симптомов во времени",
            name_en="Symptom change over time",
            questions=[7],
        ),
    )
    crud.survey_domain.create(
        db,
        obj_in=schemas.SurveyDomainCreate(
            name="Самоэффективность и знание",
            name_en="Self-efficacy and knowledge",
            questions=[15, 16],
        ),
    )
    crud.survey_domain.create(
        db,
        obj_in=schemas.SurveyDomainCreate(
            name="Влияние на социальную сферу",
            name_en="Social limitations",
            questions=[20, 21, 22, 23],
        ),
    )
    crud.survey_domain.create(
        db,
        obj_in=schemas.SurveyDomainCreate(
            name="Качество жизни",
            name_en="Quality of life",
            questions=[17, 18, 19],
        ),
    )
    crud.survey_domain.create(
        db,
        obj_in=schemas.SurveyDomainCreate(
            name="Шкала симптомов",
            name_en="Symptom score",
            questions=[8, 9, 10, 11, 12, 13, 14],
        ),
    )
    crud.survey_domain.create(
        db,
        obj_in=schemas.SurveyDomainCreate(
            name="Клиническая шкала",
            name_en="Clinical score",
            questions=[1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14],
        ),
    )
    crud.survey_domain.create(
        db,
        obj_in=schemas.SurveyDomainCreate(
            name="Общая шкала",
            name_en="Overall summary",
            questions=[
                1,
                2,
                3,
                4,
                5,
                6,
                7,
                8,
                9,
                10,
                12,
                13,
                14,
                15,
                16,
                17,
                18,
                19,
                20,
                21,
                22,
                23,
            ],
        ),
    )
