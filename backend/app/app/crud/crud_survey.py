from typing import Any, Dict, Optional, Union, Sequence
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from fastapi.encoders import jsonable_encoder

from app.crud.base import CRUDBase
from app.models.survey import (
    SurveyQuestion,
    SurveyQuestionAnswer,
    SurveyQuestionOption,
    SurveyDomain,
    Survey,
)
from app.models.patient import Patient
from app.schemas.survey_question import (
    SurveyQuestionCreate,
    SurveyQuestionUpdate,
    SurveyQuestionOptionCreate,
    SurveyQuestionOptionCreateWithId,
    SurveyQuestionOptionUpdate,
    SurveyDomainCreate,
    SurveyDomainUpdate,
)

from app.schemas.survey import SurveyCreate, SurveyUpdate
from app.models.patient import PatientDisposition


def normalize_question_options(
    option_values: Dict[str, Any],
    index: int,
    question_id: Optional[int] = None,
) -> Dict[str, Any]:
    """
    Normalize the options field of a survey question.
    Makes the value equal to the index of the option.
    Assigns the question_id
    """
    option_values["value"] = index + 1
    if question_id:
        option_values["question_id"] = question_id
    return option_values


class CRUDSurveyQuestion(
    CRUDBase[SurveyQuestion, SurveyQuestionCreate, SurveyQuestionUpdate]
):
    def create(
        self,
        db: Session,
        *,
        obj_in: SurveyQuestionCreate,
    ) -> SurveyQuestion:
        obj_in_data = jsonable_encoder(obj_in)
        # Parse all elements in options field into SurveyQuestionOption objects
        options = []
        for index, option in enumerate(obj_in_data["options"]):
            options.append(
                SurveyQuestionOption(
                    **normalize_question_options(
                        option,
                        index,
                    )
                )
            )
        obj_in_data["options"] = options

        db_obj = self.model(**obj_in_data)  # type: ignore
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(
        self,
        db: Session,
        *,
        db_obj: SurveyQuestion,
        obj_in: Union[SurveyQuestionUpdate, Dict[str, Any]],
    ) -> SurveyQuestion:
        obj_data = jsonable_encoder(db_obj)
        print(f"obj_data: {obj_data}")
        if isinstance(obj_in, dict):
            update_data = obj_in
        else:
            update_data = obj_in.dict(exclude_unset=True)
        print(f"update_data: {update_data}")
        for field in obj_data:
            if field in update_data:
                setattr(db_obj, field, update_data[field])
        if "options" in update_data:
            # First, get existing options
            options = db.scalars(
                select(SurveyQuestionOption).filter(
                    SurveyQuestionOption.question_id == db_obj.id
                )
            ).all()
            # Normalize new options
            new_options = []

            for index, option in enumerate(update_data["options"]):
                # If the option has an id, update it
                new_options.append(
                    SurveyQuestionOption(
                        **normalize_question_options(option, index, db_obj.id)
                    )
                )

            # Delete options that are not in the new options
            for option in options:
                if option not in new_options:
                    db.delete(option)

            # Add new options and update existing options
            for option in new_options:
                db.add(option)
                db.commit()
                db.refresh(option)

        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj


class CRUDSurveyQuestionOption(
    CRUDBase[
        SurveyQuestionOption,
        SurveyQuestionOptionCreate,
        SurveyQuestionOptionUpdate,
    ]
):
    def create_with_question_id(
        self, db: Session, *, obj_in: SurveyQuestionOptionCreateWithId
    ) -> SurveyQuestionOption:
        obj_in_data = jsonable_encoder(obj_in)
        db_obj = self.model(**obj_in_data)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    pass


class CRUDSurveyDomain(
    CRUDBase[
        SurveyDomain,
        SurveyDomainCreate,
        SurveyDomainUpdate,
    ]
):
    def create(
        self,
        db: Session,
        *,
        obj_in: SurveyDomainCreate,
    ) -> SurveyDomain:
        obj_in_data = jsonable_encoder(obj_in)
        # Parse all elements in questions field into SurveyQuestion objects
        # They are presented as a list of ids
        questions = []
        for question_id in obj_in_data["questions"]:
            question = db.get(SurveyQuestion, question_id)
            if question:
                questions.append(db.get(SurveyQuestion, question_id))
            else:
                raise ValueError(
                    f"Question with id {question_id} does not exist",
                )
        obj_in_data["questions"] = questions

        db_obj = self.model(**obj_in_data)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(
        self,
        db: Session,
        *,
        db_obj: SurveyDomain,
        obj_in: Union[SurveyDomainUpdate, Dict[str, Any]],
    ) -> SurveyDomain:
        obj_data = jsonable_encoder(db_obj)
        print(f"obj_data: {obj_data}")
        if isinstance(obj_in, dict):
            update_data = obj_in
        else:
            update_data = obj_in.dict(exclude_unset=True)
        print(f"update_data: {update_data}")
        for field in obj_data:
            if field in update_data:
                setattr(db_obj, field, update_data[field])
        if "questions" in update_data:
            questions = []
            for question_id in update_data["questions"]:
                questions.append(db.get(SurveyQuestion, question_id))
            setattr(db_obj, "questions", questions)

        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj


class CRUDSurvey(CRUDBase[Survey, SurveyCreate, SurveyUpdate]):
    def create(
        self,
        db: Session,
        *,
        obj_in: SurveyCreate,
        patient_id: int,
    ) -> Survey:
        obj_in_data = jsonable_encoder(obj_in)
        # First, extract all elements in answers field
        answers = obj_in_data["answers"]
        # Then, creaet the Survey object without the answers
        del obj_in_data["answers"]
        obj_in_data["patient_id"] = patient_id
        db_obj = self.model(**obj_in_data)
        # Parse all elements in answers field into SurveyQuestionAnswer objects

        for answer in answers:
            db_obj.answers.append(
                SurveyQuestionAnswer(
                    question_id=answer["question_id"], value=answer["value"]
                )
            )

        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def count_by_disposition(
        self,
        db: Session,
        disposition: PatientDisposition,
    ) -> int:
        return (
            # We want to filter by the patient's disposition, so we need to join
            # the patient table
            db.scalar(
                select(func.count(Survey.id))
                .join(Patient)
                .filter(Patient.disposition == disposition)
            )  # type: ignore
        )

    def get_multi_by_disposition(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100,
        sort_by: str = "id",
        sort_order: Optional[str] = "ASC",
        filters: Optional[Dict[str, Any]] = None,
    ) -> Sequence[Survey]:
        if filters:
            return db.scalars(
                select(self.model)
                .join(Patient)
                .filter_by(**filters)
                .order_by(
                    getattr(self.model, sort_by).asc()
                    if sort_order == "ASC"
                    else getattr(self.model, sort_by).desc()
                )
                .offset(skip)
                .limit(limit)
            ).all()

        return db.scalars(
            select(self.model)
            .order_by(
                getattr(self.model, sort_by).asc()
                if sort_order == "ASC"
                else getattr(self.model, sort_by).desc()
            )
            .offset(skip)
            .limit(limit)
        ).all()


survey_question = CRUDSurveyQuestion(SurveyQuestion)
survey_question_option = CRUDSurveyQuestionOption(SurveyQuestionOption)
survey_domain = CRUDSurveyDomain(SurveyDomain)
survey = CRUDSurvey(Survey)
