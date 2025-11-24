// in src/App.tsx
import { fetchUtils, Admin, Resource } from 'react-admin'
import simpleRestProvider from 'ra-data-simple-rest'
import authProvider from './authProvider'
import UserIcon from '@mui/icons-material/People'
import AdminPanelSettingsIcon from '@mui/icons-material/AdminPanelSettings';
import QuizIcon from '@mui/icons-material/Quiz';
import FolderIcon from '@mui/icons-material/Folder';
import PollIcon from '@mui/icons-material/Poll';
import { UserEdit, UserList, UserCreate } from './objects/users'
import { PatientCreate, PatientEdit, PatientList, PatientShow } from './objects/patients'
import { SurveyQuestionEdit, SurveyQuestionList, SurveyQuestionShow, SurveyQuestionCreate } from './objects/questions'
import { SurveyDomainEdit, SurveyDomainList, SurveyDomainShow, SurveyDomainCreate } from './objects/domains'
import { SurveyList, SurveyShow } from './objects/surveys'

const httpClient = async (url: string, options: any = {}) => {
  if (!options.headers) {
    options.headers = new Headers({ Accept: 'application/json' })
  }
  const token = localStorage.getItem('token')
  options.headers.set('Authorization', `Bearer ${token}`)
  return await fetchUtils.fetchJson(url, options)
}

const dataProvider = simpleRestProvider(import.meta.env.VITE_BASE_API_URL, httpClient)

const App = () => {
  return (
    <Admin dataProvider={dataProvider} authProvider={authProvider} disableTelemetry>
      <Resource
        name='users'
        list={UserList}
        edit={UserEdit}
        options={{ label: 'Пользователи' }}
        create={UserCreate}
        icon={AdminPanelSettingsIcon}
      />
      <Resource
        name='patients'
        list={PatientList}
        show={PatientShow}
        edit={PatientEdit}
        create={PatientCreate}
        recordRepresentation={(record: any) => `[${record.external_id}] ${record.full_name}`}
        options={{ label: 'Пациенты' }}
        icon={UserIcon}
      />
      <Resource
        name='survey_questions'
        list={SurveyQuestionList}
        edit={SurveyQuestionEdit}
        show={SurveyQuestionShow}
        create={SurveyQuestionCreate}
        icon={QuizIcon}
        recordRepresentation={(record: any) => `[${record.position}] ${record.text}`}
        options={{ label: 'Вопросы' }}
      />
      <Resource
        name='survey_domains'
        list={SurveyDomainList}
        edit={SurveyDomainEdit}
        show={SurveyDomainShow}
        create={SurveyDomainCreate}
        options={{ label: 'Домены' }}
        icon={FolderIcon}
      />
      <Resource
        name='surveys'
        list={SurveyList}
        show={SurveyShow}
        options={{ label: 'Опросы' }}
        icon={PollIcon}
      />
    </Admin>
  )
}

export default App
