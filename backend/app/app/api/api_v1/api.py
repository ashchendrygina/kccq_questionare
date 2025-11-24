from fastapi import APIRouter

from app.api.api_v1.endpoints import (
    login,
    users,
    utils,
    patients,
    survey_question,
    survey_question_option,
    survey_domain,
    get_survey,
    surveys,
    export,
    public
)

api_router = APIRouter()
api_router.include_router(login.router, tags=["login"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(utils.router, prefix="/utils", tags=["utils"])
api_router.include_router(patients.router, prefix="/patients", tags=["patients"])
api_router.include_router(
    survey_question.router,
    prefix="/survey_questions",
    tags=["survey_questions"],
)
api_router.include_router(
    survey_question_option.router,
    prefix="/survey_question_options",
    tags=["survey_question_options"],
)
api_router.include_router(
    survey_domain.router,
    prefix="/survey_domains",
    tags=["survey_domains"],
)
api_router.include_router(
    get_survey.router,
    prefix="/get_survey",
    tags=["get_survey"],
)
api_router.include_router(
    surveys.router,
    prefix="/surveys",
    tags=["surveys"],
)
api_router.include_router(
    export.router,
    prefix="/export",
    tags=["export"],
)
api_router.include_router(
    public.router,
    prefix="/public",
    tags=["public"],
)
