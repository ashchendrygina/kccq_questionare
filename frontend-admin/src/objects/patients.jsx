import { Datagrid, DateField, List, NumberField, ReferenceField, TextField, DateInput, Edit, NumberInput, SimpleForm, TextInput, SimpleList, useRecordContext, RadioButtonGroupInput, Show, TabbedShowLayout, Create, TopToolbar, EditButton, useNotify, useShowContext, Button, ReferenceManyField, ArrayField, useGetList, useGetManyReference } from 'react-admin'
import { useMediaQuery, Dialog, DialogActions, DialogContentText, DialogTitle, DialogContent, TextField as MuiTextField } from '@mui/material'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
} from 'chart.js'
import { Line } from 'react-chartjs-2'

import { useState } from 'react'
import { apiUrl } from '../authProvider'
import LinkIcon from '@mui/icons-material/Link'
import LinkOffIcon from '@mui/icons-material/LinkOff';
import SendIcon from '@mui/icons-material/Send'
import ListAltIcon from '@mui/icons-material/ListAlt';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
)

export const PatientList = () => {
  const isSmall = useMediaQuery((theme) => theme.breakpoints.down('sm'))
  if (isSmall) {
    return (
      <List>

        <SimpleList
          primaryText={record => record.external_id}
          secondaryText={record => record.date_added}
        />
      </List>
    )
  }
  return (
    <List>
      <Datagrid rowClick='show'>
        <TextField source='external_id' />
        <GenderField source='gender' />
        <TextField source='heart_failure_type' />
        <TextField source='disposition' />
        <TextField source='language' />
        <NumberField source='height' />
        <NumberField source='weight' />
        <NumberField source='systolic' />
        <NumberField source='diastolic' />
        <DateField source='date_added' />
      </Datagrid>
    </List>
  )
}

const PatientShowActions = () => {
  const { record, refetch } = useShowContext()
  const notify = useNotify()
  const [loading, setLoading] = useState(false)
  const [sendMessageDialogOpen, setSendMessageDialogOpen] = useState(false)
  const [sendMessageText, setSendMessageText] = useState('')

  const handleUnlinkTelegram = async () => {
    // Show confirm alert
    if (confirm('Вы уверены, что хотите отвязать Telegram?')) {
      handleGenerateTelegramInvite()
    }
  }

  const handleGenerateTelegramInvite = async () => {
    setLoading(true)
    const token = localStorage.getItem('token')
    try {
      await fetch(`${apiUrl}/patients/${record.id}/invite`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`
        }
      })
      notify('Код приглашения в Telegram сгенерирован', { type: 'success' })
    } catch (e) {
      notify('Ошибка при генерации кода приглашения в Telegram', { type: 'error' })
    } finally {
      setLoading(false)
      refetch()
    }
  }

  const sendTelegramMessage = async () => {
    setLoading(true)
    const token = localStorage.getItem('token')
    try {
      const response = await fetch(`${apiUrl}/patients/${record.id}/send_message`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`
        },
        body: JSON.stringify({ msg: sendMessageText })
      })
      if (response.status == 200) notify('Сообщение отправлено', { type: 'success' })
      else notify('Ошибка при отправке сообщения', { type: 'error' })
    } catch (e) {
      notify('Ошибка при отправке сообщения', { type: 'error' })
    } finally {
      setSendMessageDialogOpen(false)
      setSendMessageText('')
      setLoading(false)
      refetch()
    }
  }

  const send_questionnaire = async () => {
    if (confirm('Вы уверены, что хотите отправить анкету?')) {
      setLoading(true)
      const token = localStorage.getItem('token')
      try {
        const response = await fetch(`${apiUrl}/patients/${record.id}/send_survey`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${token}`
          },
        })
        if (response.status == 200) notify('Анкета отправлена', { type: 'success' })
        else notify('Ошибка при отправке анкеты', { type: 'error' })
      } catch (e) {
        notify('Ошибка при отправке анкеты', { type: 'error' })
      }
      setLoading(false)
      refetch()
    }
  }

  if (record == null || record.telegram_id == null) {
    return (
      (
        <TopToolbar>
          <Button startIcon={<LinkIcon />} label='Сгенерировать код приглашения' onClick={handleGenerateTelegramInvite} disabled={loading} />
          <EditButton />
        </TopToolbar>
      )
    )
  }
  return (
    <TopToolbar>
      <Button startIcon={<LinkOffIcon />} label='Отвязать Telegram' onClick={handleUnlinkTelegram} disabled={loading} />
      <Button startIcon={<SendIcon />} label='Отправить сообщение' onClick={() => setSendMessageDialogOpen(true)} disabled={loading} />
      <Button startIcon={<ListAltIcon />} label='Отправить анкету' onClick={send_questionnaire} disabled={loading} />
      <EditButton />
      <Dialog
        open={sendMessageDialogOpen}
        onClose={() => setSendMessageDialogOpen(false)}
        maxWidth='lg'
      >
        <DialogTitle>Отправить сообщение</DialogTitle>
        <DialogContent>
          <DialogContentText>
            Введите текст сообщения
          </DialogContentText>
          <MuiTextField
            autoFocus
            margin='dense'
            id='name'
            label='Сообщение'
            type='text'
            fullWidth
            value={sendMessageText}
            onChange={(e) => setSendMessageText(e.target.value)}
            multiline
          />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setSendMessageDialogOpen(false)}>Отмена</Button>
          <Button onClick={() => sendTelegramMessage()}>Отправить</Button>
        </DialogActions>
      </Dialog>
    </TopToolbar>
  )
}

const SurveyPanel = () => {
  return (
    <ArrayField source='answers'>
      <Datagrid bulkActionButtons={false}>
        <ReferenceField source='question_id' reference='survey_questions' link='show' />
        <NumberField source='value' />
      </Datagrid>
    </ArrayField>
  )
}

function djb2 (str) {
  let hash = 5381
  for (let i = 0; i < str.length; i++) {
    hash = ((hash << 5) + hash) + str.charCodeAt(i) /* hash * 33 + c */
  }
  return hash
}

function hashStringToColor (str) {
  const hash = djb2(str)
  const r = (hash & 0xFF0000) >> 16
  const g = (hash & 0x00FF00) >> 8
  const b = hash & 0x0000FF
  return '#' + ('0' + r.toString(16)).substr(-2) + ('0' + g.toString(16)).substr(-2) + ('0' + b.toString(16)).substr(-2)
}

const SurveyResultsGraph = () => {
  const { record } = useShowContext()
  const { data: domainsData, isLoading: isLoadingDomainsData } = useGetList(
    'survey_domains'
  )

  const { data: surveysData, isLoading: isLoadingSurveysData } = useGetManyReference(
    'surveys',
    {
      target: 'patient_id',
      id: record.id,
      sort: { field: 'date_added', order: 'ASC' },
      pagination: { page: 1, perPage: 100 }
    }
  )
  if (record == undefined) return <p> Loading record... </p>
  if (isLoadingDomainsData) return <p> Loading domains... </p>
  if (domainsData == undefined) return <p> Error </p>
  if (isLoadingSurveysData) return <p> Loading surveys... </p>
  console.log(record)
  // The dates are in the form of YYYY-MM-DDTHH:MM:SS.000
  // We need to extract only the date part
  const labels = surveysData.map((answer) => answer.date_added.split('T')[0])
  console.log(labels)
  console.log(surveysData)
  console.log(domainsData)

  const count_question_answers = (question_id, domain) => {
    console.log("Looking for question " + question_id + " in domain " + domain.name)
    const question = domain.questions.find((question) => question.id == question_id)
    console.log(question)
    console.log(question.options.length)
    if (question == undefined) return 1
    if (question.options.length > 0) return question.options.length - 1
    return 1
  }

  const datasets = domainsData.map((domain) => {
    const domainQuestions = domain.questions.map((question) => question.id)
    console.log(domainQuestions)
    // Find a mean value of all answers in a domain
    const data = surveysData.map((surveyAnswer) => {
      const domainAnswers = surveyAnswer.answers.filter((answer) => domainQuestions.includes(answer.question_id))
      console.log(domainAnswers)
      const domainAnswersValues = domainAnswers.map((answer) => (answer.value - 1) / count_question_answers(answer.question_id, domain) * 100)
      console.log(domainAnswersValues)
      const domainAnswersMean = domainAnswersValues.reduce((a, b) => a + b, 0) / domainAnswersValues.length
      console.log(domainAnswersMean)
      return domainAnswersMean
    })
    return {
      label: domain.name,
      data,
      fill: false,
      borderColor: hashStringToColor(domain.name)
    }
  })
  console.log(datasets)
  const data = {
    labels,
    datasets
  }

  const options = {
    scales: {
      yAxes: [
        {
          ticks: {
            beginAtZero: true,
            min: 0,
            max: 5
          }
        }
      ]
    }
  }

  return (
    <Line data={data} options={options} />
  )
}

export const PatientShow = () => (
  <Show actions={<PatientShowActions />}>
    <TabbedShowLayout>
      <TabbedShowLayout.Tab label='Общая информация'>
        <TextField source='id' />
        <TextField source='external_id' label='Внешний ID' />
        <TextField source='gender' label='Пол' />
        <NumberField source='height' label='Рост (см)' />
        <NumberField source='weight' label='Вес (кг)' />
        <NumberField source='systolic' label='Систолическое артериальное давление' />
        <NumberField source='diastolic' label='Диастолическое артериальное давление' />
        <TextField source='heart_failure_type' label='Тип ХСН' />
        <TextField source='disposition' label='Расположение' />
        <TextField source='language' label='Язык анкеты' />
        <TextField source='telegram_id' emptyText='Не привязан' />
        <TextField source='invite_code' label='Код приглашения в Telegram' emptyText='Отсутствует' />
        <DateField source='date_added' label='Дата добавления' />
      </TabbedShowLayout.Tab>
      <TabbedShowLayout.Tab label='Последние измерения'>
        <ReferenceManyField
          reference='surveys'
          target='patient_id'
          sort={{ field: 'date_added', order: 'DESC' }}
          perPage={10}
        >
          <SurveyResultsGraph />
          <Datagrid expand={<SurveyPanel />}>
            <DateField source='date_added' label='Дата' />
            <NumberField source='systolic' />
            <NumberField source='diastolic' />
            <NumberField source='heart_rate' />
            <TextField source='diuretic_type' />
            <NumberField source='diuretic_dose' />
            <NumberField source='weight' />
          </Datagrid>
        </ReferenceManyField>
      </TabbedShowLayout.Tab>

    </TabbedShowLayout>
  </Show>
)

export const PatientEdit = () => (
  <Edit>
    <SimpleForm>
      <TextInput disabled source='id' />
      <TextInput source='external_id' label='Внешний ID' />
      <RadioButtonGroupInput
        required source='gender' label='Пол' choices={[
          { id: 'MALE', name: 'Мужской' },
          { id: 'FEMALE', name: 'Женский' },
          { id: 'OTHER', name: 'Неизвестен' }
        ]}
      />
      <NumberInput source='height' label='Рост (см)' max={250} min={10} />
      <NumberInput source='weight' label='Вес (кг)' />
      <NumberInput source='systolic' label='Систолическое артериальное давление' />
      <NumberInput source='diastolic' label='Диастолическое артериальное давление' />
      <RadioButtonGroupInput
        required source='heart_failure_type' label='Тип ХСН' choices={[
          { id: 'HFrEF', name: 'ХСНнФВ' },
          { id: 'HFpEF', name: 'ХСНсФВ' }
        ]}
      />
      <RadioButtonGroupInput
        required source='disposition' label='Расположение' choices={[
          { id: 'STATIONARY', name: 'Стационар' },
          { id: 'AMBULATORY', name: 'Амбулаторный' },
        ]}
      />
      <RadioButtonGroupInput
        required source='language' label='Язык анкеты' choices={[
          { id: 'RU', name: 'Русский' },
          { id: 'EN', name: 'Английский' },
        ]}
      />
      <TextInput disabled source='telegram_id' />
      <TextInput disabled source='invite_code' label='Код приглашения в Telegram' />
      <DateInput disabled source='date_added' label='Дата добавления' />
    </SimpleForm>
  </Edit>
)

export const PatientCreate = () => (
  <Create>
    <SimpleForm>
      <TextInput required source='external_id' label='Внешний ID' />
      <RadioButtonGroupInput
        required source='gender' label='Пол' defaultValue='OTHER' choices={[
          { id: 'MALE', name: 'Мужской' },
          { id: 'FEMALE', name: 'Женский' },
          { id: 'OTHER', name: 'Неизвестен' }
        ]}
      />
      <NumberInput required source='height' label='Рост (см)' max={250} min={10} />
      <NumberInput required source='weight' label='Вес (кг)' />
      <NumberInput required source='systolic' label='Систолическое артериальное давление' />
      <NumberInput required source='diastolic' label='Диастолическое артериальное давление' />
      <RadioButtonGroupInput
        required source='heart_failure_type' label='Тип ХСН' defaultValue='HFrEF' choices={[
          { id: 'HFrEF', name: 'ХСНнФВ' },
          { id: 'HFpEF', name: 'ХСНсФВ' }
        ]}
      />
      <RadioButtonGroupInput
        required source='disposition' label='Расположение' defaultValue='STATIONARY' choices={[
          { id: 'STATIONARY', name: 'Стационар' },
          { id: 'AMBULATORY', name: 'Амбулаторный' },
        ]}
      />
      <RadioButtonGroupInput
        required source='language' label='Язык анкеты' defaultValue='RU' choices={[
          { id: 'RU', name: 'Русский' },
          { id: 'EN', name: 'Английский' },
        ]}
      />
    </SimpleForm>
  </Create>
)

const GenderField = ({ source }) => {
  const record = useRecordContext()
  if (!record) return null
  switch (record[source]) {
    case 'MALE':
      return (<span>М</span>)
    case 'FEMALE':
      return (<span>Ж</span>)
    default:
      return (<span>?</span>)
  }
}
