"""Export patient survey results to Excel file."""
from typing import Optional
import xlsxwriter
from app import crud
from app.models.survey import Survey, SurveyDomain
from app.models.patient import PatientDisposition


def calculate_domain_score(domain: SurveyDomain, survey: Survey) -> float:
    """Calculate the score for a domain. It is a mean of all the answers in the domain.
    Answer may be missing, in which case it is ignored.
    """
    score = 0
    questions_count = 0
    for question in domain.questions:
        options_count = len(question.options) - 1
        if options_count <= 0:
            options_count = 1
        answer = next((a for a in survey.answers if a.question_id == question.id), None)
        if answer:
            score += (answer.value - 1) / options_count * 100
            questions_count += 1
        else:
            score += 2 / options_count * 100
            questions_count += 1
    return score / questions_count if questions_count > 0 else 0


def export_surveys(output, db, disposition: Optional[PatientDisposition] = None):
    """Export patient survey results to Excel file."""
    workbook = xlsxwriter.Workbook(output, {"in_memory": True})

    bold = workbook.add_format(
        {
            "bold": True,
            "align": "center",
            "border": True,
            "text_wrap": True,
            "valign": "vcenter",
        }
    )

    date_format = workbook.add_format({"num_format": "dd.mm.yyyy"})
    float_format = workbook.add_format({"num_format": "0.00"})

    worksheet_patients = workbook.add_worksheet("Пациенты")
    worksheet_patients.set_column(0, 200, 20)
    worksheet_patients.set_row(0, 40)
    worksheet_patients.write(0, 0, "ID", bold)
    worksheet_patients.write(0, 1, "Пол", bold)
    worksheet_patients.write(0, 2, "Рост", bold)
    worksheet_patients.write(0, 3, "Вес", bold)
    worksheet_patients.write(0, 4, "Систолическое давление", bold)
    worksheet_patients.write(0, 5, "Диастолическое давление", bold)
    worksheet_patients.write(0, 6, "Тип сердечной недостаточности", bold)
    worksheet_patients.write(0, 7, "Дата добавления", bold)

    patients_count = (
        crud.patient.count(db=db)
        if not disposition
        else crud.patient.count_by_disposition(db=db, disposition=disposition)
    )

    for i in range(0, patients_count, 100):
        patients = crud.patient.get_multi(
            db=db,
            skip=i,
            limit=100,
            filters={"disposition": disposition} if disposition else None,
        )
        for j, patient in enumerate(patients):
            worksheet_patients.write(j + 1, 0, patient.external_id)
            worksheet_patients.write(j + 1, 1, patient.gender.value)
            worksheet_patients.write(j + 1, 2, patient.height)
            worksheet_patients.write(j + 1, 3, patient.weight)
            worksheet_patients.write(j + 1, 4, patient.systolic)
            worksheet_patients.write(j + 1, 5, patient.diastolic)
            worksheet_patients.write(
                j + 1,
                6,
                patient.heart_failure_type.value,
            )
            worksheet_patients.write(
                j + 1,
                7,
                patient.date_added,
                date_format,
            )

    worksheet_surveys = workbook.add_worksheet("Опросы")
    worksheet_surveys.set_column(0, 200, 20)
    worksheet_surveys.set_row(0, 40)
    worksheet_surveys.write(0, 0, "ID пациента", bold)
    worksheet_surveys.write(0, 1, "Дата", bold)
    worksheet_surveys.write(0, 2, "Вес", bold)
    worksheet_surveys.write(0, 3, "Систолическое давление", bold)
    worksheet_surveys.write(0, 4, "Диастолическое давление", bold)
    worksheet_surveys.write(0, 5, "Пульс", bold)
    worksheet_surveys.write(0, 6, "Тип диуретика", bold)
    worksheet_surveys.write(0, 7, "Доза диуретика", bold)

    # Load all questions first and for each question create a column
    question_count = crud.survey_question.count(db=db)
    questions = []
    for i in range(0, question_count, 100):
        questions += crud.survey_question.get_multi(db=db, skip=i, limit=100)
    for i, question in enumerate(questions):
        worksheet_surveys.write(0, 8 + i, f"Вопрос {question.position}", bold)

    # Load all domains and for each domain create a column
    domain_count = crud.survey_domain.count(db=db)
    domains = []
    for i in range(0, domain_count, 100):
        domains += crud.survey_domain.get_multi(db=db, skip=i, limit=100)
    for i, domain in enumerate(domains):
        worksheet_surveys.write(0, 8 + question_count + i, f"Домен {domain.name}", bold)

    # For each survey create a row
    survey_count = (
        crud.survey.count(db=db)
        if not disposition
        else crud.survey.count_by_disposition(db=db, disposition=disposition)
    )
    for i in range(0, survey_count, 100):
        surveys = crud.survey.get_multi_by_disposition(
            db=db,
            skip=i,
            limit=100,
            filters={"disposition": disposition} if disposition else None,
        )
        for j, survey in enumerate(surveys):
            worksheet_surveys.write(j + 1, 0, survey.patient.external_id)
            worksheet_surveys.write(j + 1, 1, survey.date_added, date_format)
            worksheet_surveys.write(j + 1, 2, survey.weight)
            worksheet_surveys.write(j + 1, 3, survey.systolic)
            worksheet_surveys.write(j + 1, 4, survey.diastolic)
            worksheet_surveys.write(j + 1, 5, survey.heart_rate)
            worksheet_surveys.write(j + 1, 6, survey.diuretic_type.value)
            worksheet_surveys.write(j + 1, 7, survey.diuretic_dose)
            for k, answer in enumerate(survey.answers):
                worksheet_surveys.write(j + 1, 8 + k, answer.value)
            for k, domain in enumerate(domains):
                worksheet_surveys.write(
                    j + 1,
                    8 + question_count + k,
                    calculate_domain_score(domain, survey),
                    float_format,
                )

    workbook.close()
