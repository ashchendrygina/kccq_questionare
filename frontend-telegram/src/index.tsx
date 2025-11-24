import React, { useState } from 'react';
import ReactDOM from 'react-dom/client';
import {
  useThemeParams,
} from '@vkruglikov/react-telegram-web-app';
import { ConfigProvider, theme, Alert, Space, Spin, Layout, Button, Typography, InputNumber } from 'antd';
import 'antd/dist/reset.css';

import './index.css';

import { QueryClient, QueryClientProvider, useQuery } from '@tanstack/react-query';

interface IQuestionAnswerOption {
  id: number;
  text: string;
  text_en: string;
  value: number;
  question_id: number;
}

interface IQuestion {
  id: number;
  position: number;
  text: string;
  text_en: string;
  options: IQuestionAnswerOption[];
}

interface ISurveyResponse {
  questions: IQuestion[];
  language: string;
}

enum DiureticType {
  None = "NONE",
  Furosemide = "FUROSEMIDE",
  Torasemide = "TORASEMIDE",
}

interface IAnswerData {
  question_id: number;
  value: number | null;
}

interface IAnswer {
  answers: IAnswerData[];
  weight: number;
  systolic: number;
  diastolic: number;
  heart_rate: number;
  diuretic_type: DiureticType;
  diuretic_dose: number;
}

const queryClient = new QueryClient();

const App = () => {
  return (
    <QueryClientProvider client={queryClient}>
      <SurveyLoader />
    </QueryClientProvider>
  );
};

const SurveyLoader = () => {

  const [colorScheme, themeParams] = useThemeParams();

  // Get the token from the page URL
  const token = new URLSearchParams(window.location.search).get('token');

  const apiUrl = import.meta.env.VITE_BASE_API_URL

  const query = useQuery<ISurveyResponse, Error>(['get'], async () => {
    const response = await fetch(
      `${apiUrl}/get_survey/${token}`,
    );
    console.log(response);
    if (!response.ok) {
      throw new Error(response.statusText);
    }
    const data = await response.json();
    console.log(data);
    return data;
  });

  const WebApp = typeof window !== 'undefined' ? window.Telegram.WebApp : null;

  const onSurveyComplete = async (answers: IAnswer) => {
    console.log(answers);
    // Remove all answers with null values
    answers.answers = answers.answers.filter((answer) => answer.value !== null);
    const response = await fetch(
      `${apiUrl}/get_survey/${token}`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(answers),
      },
    );
    console.log(response);
    if (!response.ok) {
      throw new Error(response.statusText);
    }
    if (WebApp) WebApp.close()
  };




  return (
      <ConfigProvider
        theme={
          themeParams.text_color
            ? {
                algorithm:
                  colorScheme === 'dark'
                    ? theme.darkAlgorithm
                    : theme.defaultAlgorithm,
                token: {
                  colorText: themeParams.text_color,
                  colorPrimary: themeParams.button_color,
                  colorBgBase: themeParams.bg_color,
                },
              }
            : undefined
        }
      >
      <div className="contentWrapper">
        {query.isLoading && <div>
          <div className="loader">
          <Spin tip="Загружаем анкету" size="large">
          </Spin>
        </div>
        </div>}
        {query.isError && <div>
          Ошибка загрузки: {query.error?.message}
          <p></p>
          Возможно вы уже прошли эту анкету, и нужно дождаться следующей.
        </div>}
        {query.data !== undefined && (
          <div className="questions">
            <Survey
              token={token ?? ''}
              questions={query.data.questions}
              language={query.data.language}
              onSurveyComplete={onSurveyComplete}
            />
          </div>
        )}

        </div>
      </ConfigProvider>
  );
};


const Survey = (
  {
    token,
    questions,
    language,
    onSurveyComplete,
  }: {
      token: string;
      questions: IQuestion[];
      language: string;
      onSurveyComplete: (answers: IAnswer) => void;
  }
): JSX.Element => {

  const [answers, setAnswers] = React.useState<IAnswer>({
    answers: questions.map((question) => ({
      question_id: question.id,
      value: null,
    })),
    weight: 0,
    systolic: 0,
    diastolic: 0,
    heart_rate: 0,
    diuretic_type: DiureticType.None,
    diuretic_dose: 0,
  });

  const sortedQuestions = questions.sort((a, b) => a.position - b.position);

  const [currentQuestionIndex, setCurrentQuestionIndex] = React.useState(0);



  const WebApp = typeof window !== 'undefined' ? window.Telegram.WebApp : null;
  // Use react hook to call function from WebApp when this component is mounted
  React.useEffect(() => {
    if (WebApp) {
      WebApp.expand();
      WebApp.enableClosingConfirmation();
    }
  }, [WebApp]);

  // Call function from WebApp currentQuestionIndex is changed
  React.useEffect(() => {
    if (WebApp) {
      if (currentQuestionIndex === 0) {
        WebApp.BackButton.hide();
      } else {
        WebApp.BackButton.show();
        WebApp.BackButton.onClick(() => {
          setCurrentQuestionIndex(currentQuestionIndex - 1);
        }
        );
      }
    }
  }, [currentQuestionIndex, WebApp]);


  const onQuestionAnswer = (answer: IAnswerData) => {
    const newAnswers = answers.answers.map((a) =>
      a.question_id === answer.question_id ? answer : a,
    );
    setAnswers({
      ...answers,
      answers: newAnswers,
    });
    setCurrentQuestionIndex(currentQuestionIndex + 1);
  };


  return (
    <>
      {currentQuestionIndex < sortedQuestions.length && (
        <Question
          currentAnswer={answers.answers.find(
            (answer) => answer.question_id === sortedQuestions[currentQuestionIndex].id,
          )?.value ?? null}
          question={sortedQuestions[currentQuestionIndex]}
          language={language}
          onAnswer={onQuestionAnswer}
        />
      )}
      {currentQuestionIndex === sortedQuestions.length && (
        <QuestionWeight
          onAnswer={(weight) => {
            setAnswers({
              ...answers,
              weight,
            });
            setCurrentQuestionIndex(currentQuestionIndex + 1);
          }}
          language={language}
          value={answers.weight}
        />
      )}
      {currentQuestionIndex === sortedQuestions.length + 1 && (
        <QuestionBloodPressure
          onAnswer={(answer: IBloodPressureData) => {
            setAnswers({
              ...answers,
              systolic: answer.systolic,
              diastolic: answer.diastolic,
              heart_rate: answer.heartRate,
            });
            setCurrentQuestionIndex(currentQuestionIndex + 1);
          }}
          systolic={answers.systolic}
          diastolic={answers.diastolic}
          heartRate={answers.heart_rate}
          language={language}
        />
      )}
      {currentQuestionIndex === sortedQuestions.length + 2 && (
        <QuestionDiuretic
          onAnswer={(answer: { type: DiureticType; dosage: number }) => {
            setAnswers({
              ...answers,
              diuretic_type: answer.type,
              diuretic_dose: answer.dosage,
            });
            setCurrentQuestionIndex(currentQuestionIndex + 1);
          }}
          diureticType={answers.diuretic_type}
          diureticDosage={answers.diuretic_dose}
          language={language}
        />
      )}
      {currentQuestionIndex === sortedQuestions.length + 3 && (
        <QuestionConfirm
          answers={answers}
          questions={questions}
          onConfirm={() => onSurveyComplete(answers)}
          language={language}
        />

      )}
    </>
  );
};


const Question = (
  {
    currentAnswer,
    question,
    language,
    onAnswer,
  }: {
    currentAnswer: number | null;
    question: IQuestion;
      onAnswer: (answer: IAnswerData) => void;
    language: string;
  }
): JSX.Element => {
  const [selectedOption, setSelectedOption] = React.useState<number | null>(
    currentAnswer ?? null,
  );

  // Hook to set the selected option to the current answer when the question changes
  React.useEffect(() => {
    setSelectedOption(currentAnswer ?? null);
  }, [currentAnswer]);

  return (
    <div className="question">
      <Layout.Header>
        <Typography.Title level={3}>
          {language === 'EN' ? question.text_en : question.text}
        </Typography.Title>
      </Layout.Header>
      <Layout.Content>
        <Space direction="vertical" className='question_body' size={'middle'}>
          {question.options.sort(
            (a, b) => a.value - b.value,
          ).map((option) => (
            <Button
              block
              size='large'
              key={option.id}
              style={{whiteSpace: "normal",height:'auto',marginBottom:'10px'}}
              type={selectedOption === option.value ? 'primary' : 'default'}
              onClick={() => selectedOption === option.value ? setSelectedOption(null) : setSelectedOption(option.value)}
            >
              {language === 'EN' ? option.text_en : option.text}
            </Button>
          ))}
        </Space>
      </Layout.Content>
      <Layout.Footer>
        <Button
          type={selectedOption === null ? 'default' : 'primary'}
          block
          size='large'
          onClick={() => {
              onAnswer({
                question_id: question.id,
                value: selectedOption,
              });
              setSelectedOption(null);
          }}
        >
          {selectedOption === null ? language === 'EN' ? 'Skip' : 'Пропустить' : language === 'EN' ? 'Next' : 'Далее'}
        </Button>
      </Layout.Footer>
    </div>
  );
};

// Screen to ask the user's weight
const QuestionWeight = (
  {
    value,
    language,
    onAnswer,
  }: {
      value: number;
      language: string;
      onAnswer: (answer: number) => void;
  }
): JSX.Element => {
  const [weight, setWeight] = React.useState(value);

  return (
    <div className="question">
      <Layout.Header>
        <Typography.Title level={3}>
          {language === 'EN' ? 'What is your weight?' : 'Какой у вас вес?'}
        </Typography.Title>
      </Layout.Header>
      <Layout.Content className='question_body'>
        <InputNumber
          style={{ width: '100%' }}
            min={10}
          max={200}
          controls
          autoFocus
            value={weight === 0 ? undefined : weight}
            addonAfter={language === 'EN' ? 'kg' : 'кг'}
          onChange={(value) => setWeight(value as number)}
          precision={0}
          />
      </Layout.Content>
      <Layout.Footer>
        <Button
          type="primary"
          block
          size='large'
          onClick={() => {
            onAnswer(weight);
          }}

          disabled={weight === 0}
        >
          {language === 'EN' ? 'Next' : 'Далее'}
        </Button>
      </Layout.Footer>
    </div>
  );
};

// Ask the user for its blood pressure and heart rate
interface IBloodPressureData {
  systolic: number;
  diastolic: number;
  heartRate: number;
}

const QuestionBloodPressure = (
  {
    systolic,
    diastolic,
    heartRate,
    language,
    onAnswer,
  }: {
      systolic: number;
      diastolic: number;
      heartRate: number;
      language: string;
     onAnswer: (answer: IBloodPressureData) => void;
    }): JSX.Element => {
  const [systolicValue, setSystolicValue] = React.useState(systolic);
  const [diastolicValue, setDiastolicValue] = React.useState(diastolic);
  const [heartRateValue, setHeartRateValue] = React.useState(heartRate);

  return (
    <div className="question">
      <Layout.Header>
        <Typography.Title level={3}>
          {language === 'EN' ? 'What is your blood pressure and heart rate?' : 'Какое у вас давление и пульс?'}
        </Typography.Title>
      </Layout.Header>
      <Layout.Content className='question_body'>
        <Space direction="vertical" className='question_body' size={'middle'}>
          <InputNumber
            style={{ width: '100%' }}
            min={30}
            max={300}
            controls
            autoFocus
            value={systolicValue === 0 ? undefined : systolicValue}
            addonBefore={language === 'EN' ? 'Syst' : 'Сист'}
            addonAfter={language === 'EN' ? 'mm Hg' : 'мм рт. ст.'}
            onChange={(value) => setSystolicValue(value as number)}
            precision={0}
          />
          <InputNumber
            style={{ width: '100%' }}
            min={30}
            max={300}
            controls
            value={diastolicValue === 0 ? undefined : diastolicValue}
            addonBefore={language === 'EN' ? 'Diast' : 'Диаст'}
            addonAfter={language === 'EN' ? 'mm Hg' : 'мм рт. ст.'}
            onChange={(value) => setDiastolicValue(value as number)}
            precision={0}
          />
          <InputNumber
            style={{ width: '100%' }}
            min={10}
            max={300}
            controls
            value={heartRateValue === 0 ? undefined : heartRateValue}
            addonBefore={language === 'EN' ? 'Heart rate' : 'Пульс'}
            addonAfter={language === 'EN' ? 'bpm' : 'уд/мин'}
            onChange={(value) => setHeartRateValue(value as number)}
            precision={0}
          />
        </Space>
      </Layout.Content>
      <Layout.Footer>
        <Button
          type="primary"
          block
          size='large'
          onClick={() => {
            onAnswer({
              systolic: systolicValue,
              diastolic: diastolicValue,
              heartRate: heartRateValue,
            });
          }}
          disabled={systolicValue === 0 || diastolicValue === 0 || heartRateValue === 0 || systolicValue < diastolicValue}
        >
          {language === 'EN' ? 'Next' : 'Далее'}
        </Button>
        <Alert
          message={language === 'EN' ? 'The highest pressure is systolic, the lowest is diastolic.' :
          "Наибольшее давление — систолическое, наименьшее — диастолическое." }
          type="info"
          showIcon
          style={{ marginTop: '1rem' }}
        />
      </Layout.Footer>
    </div>
  );
};

// Ask the user if they are using diuretics and if they do, ask for the dosage
const QuestionDiuretic = (
  {
    diureticType,
    diureticDosage,
    language,
    onAnswer,
  }: {
      diureticType: DiureticType;
      diureticDosage: number;
      language: string;
      onAnswer: (answer: { type: DiureticType; dosage: number }) => void;
  }
): JSX.Element => {
  const [type, setType] = React.useState(diureticType);
  const [dosage, setDosage] = React.useState(diureticDosage);

  return (
    <div className="question">
      <Layout.Header>
        <Typography.Title level={3}>
          {language === 'EN' ? 'Are you taking diuretics?' :
            "Вы принимаете диуретики?"}
        </Typography.Title>
      </Layout.Header>
      <Layout.Content className='question_body'>
        <Space direction="vertical" className='question_body' size={'middle'}>
          <Button
            type={type === DiureticType.None ? 'primary' : 'default'}
            block
            size='large'
            onClick={() => {
              setType(DiureticType.None);
              setDosage(0);
            }}
          >
            {language === 'EN' ? 'No' : 'Нет'}
          </Button>
          <Button
            type={type === DiureticType.Furosemide ? 'primary' : 'default'}
            block
            size='large'
            onClick={() => {
              setType(DiureticType.Furosemide);
            }}
          >
            {language === 'EN' ? 'Furosemide' : 'Фуросемид'}
          </Button>
          <Button
            type={type === DiureticType.Torasemide ? 'primary' : 'default'}
            block
            size='large'
            onClick={() => {
              setType(DiureticType.Torasemide);
            }}
          >
            {language === 'EN' ? 'Torasemide' : 'Торасемид'}
          </Button>
          {type !== DiureticType.None && (
            <InputNumber
              style={{ width: '100%' }}
              min={1}
              max={1000}
              controls
              autoFocus
              value={dosage === 0 ? undefined : dosage}
              addonAfter={language === 'EN' ? 'mg' : 'мг'}
              onChange={(value) => setDosage(value as number)}
              precision={0}
            />
          )}
        </Space>
      </Layout.Content>
      <Layout.Footer>
        <Button
          type="primary"
          block
          size='large'
          onClick={() => {
            onAnswer({ type, dosage });
          }}
          disabled={type !== DiureticType.None && dosage === 0}
        >
          {language === 'EN' ? 'Next' : 'Далее'}
        </Button>
      </Layout.Footer>
    </div>
  );
};

// Show all the data that was entered and ask the user to confirm
const QuestionConfirm = (
  {
    answers,
    questions,
    language,
    onConfirm,
  }: {
      answers: IAnswer;
      questions: IQuestion[];
      language: string;
      onConfirm: () => void;
  }
): JSX.Element => {
  return (
    <div className="question">
      <Layout.Header>
        <Typography.Title level={3}>
          {language === 'EN' ? 'Please check the entered data' :
          "Проверьте введенные данные" }
        </Typography.Title>
      </Layout.Header>
      <Layout.Content className='question_body'>
        <Space direction="vertical" className='question_body' size={'middle'} style={{textAlign: 'left'
        }}>
          {
            questions.map((question, index) => {
              const answer = answers.answers.find((answer) => answer.question_id === question.id);
              if (answer === undefined) {
                return null;
              }
              return (
                <div key={index}>
                  <Typography.Text strong>
                    {language === 'EN' ? question.text_en : question.text}
                  </Typography.Text>
                  <p />
                  <Typography.Text>
                    { language === 'EN' ? question.options.find((option) => option.value === answer.value)?.text_en :
                      question.options.find((option) => option.value === answer.value)?.text}
                  </Typography.Text>
                </div>
              );
            })
          }
          {/* also show weight, blood pressure and heart rate */}
          <Typography.Text strong>
            {language === 'EN' ? 'Weight' : 'Вес'}
          </Typography.Text>
          <Typography.Text>
            {answers.weight} {language === 'EN' ? 'kg' : 'кг'}
          </Typography.Text>
          <Typography.Text strong>
            {language === 'EN' ? 'Blood pressure' : 'Артериальное давление'}
          </Typography.Text>
          <Typography.Text>
            {answers.systolic}/{answers.diastolic} {language === 'EN' ? 'mmHg' : 'мм рт. ст.'}
          </Typography.Text>
          <Typography.Text strong>
            {language === 'EN' ? 'Heart rate' : 'Пульс'}
          </Typography.Text>
          <Typography.Text>
            {answers.heart_rate} {language === 'EN' ? 'bpm' : 'уд/мин'}
          </Typography.Text>
          <Typography.Text strong>
            {language === 'EN' ? 'Diuretic' : 'Диуретик'}
          </Typography.Text>
          <Typography.Text>
            {answers.diuretic_type === DiureticType.None ? (language === 'EN' ? 'No' : 'Нет')
              : answers.diuretic_type === DiureticType.Furosemide ? (language === 'EN' ? 'Furosemide' : 'Фуросемид')
                : (language === 'EN' ? 'Torasemide' : 'Торасемид')}
          </Typography.Text>
          {answers.diuretic_type !== DiureticType.None && (
            <Typography.Text>
              {answers.diuretic_dose} {language === 'EN' ? 'mg' : 'мг'}
            </Typography.Text>
          )}


        </Space>
      </Layout.Content>
      <Layout.Footer>
        <Button
          type="primary"
          block
          size='large'
          onClick={onConfirm}
        >
          {language === 'EN' ? 'Send data' : 'Отправить данные'}
        </Button>
      </Layout.Footer>
    </div>
  );
};


const root = ReactDOM.createRoot(
  document.getElementById('root') as HTMLElement,
);

root.render(<App />);
