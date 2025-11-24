import { ArrayField, ChipField, Datagrid, DateField, List, NumberField, ReferenceField, SingleFieldList, TextField, Show, SimpleShowLayout, TopToolbar, useNotify, Button } from 'react-admin'
import download from 'downloadjs';
import { apiUrl } from '../authProvider'
import FileDownloadIcon from '@mui/icons-material/FileDownload';
import { useState } from 'react';



const SurveyShowActions = () => {
  const notify = useNotify()
  const [loading, setLoading] = useState(false)

  const downloadExport = async (export_type: string) => {
    const token = localStorage.getItem('token')
    setLoading(true)

    // Download xlsx file from api using downloadjs
    try {
      const response = await fetch(`${apiUrl}/export/${export_type}`, {
        method: 'GET',
        headers: {
          Authorization: `Bearer ${token}`,
        },
      })
      const blob = await response.blob()
      // Generate filename from Content-Disposition header
      if (!response.headers.get('Content-Disposition')) {
        throw new Error('Content-Disposition header is missing')
      }
      const filename = response.headers.get('Content-Disposition')?.split('filename=')[1] || 'export.xlsx'
      console.warn(filename)
      download(blob, filename)
    } catch (error) {
      notify(`Ошибка при экспорте данных: ${error.message}`)
    }
    setLoading(false)
  }

  return (
    <TopToolbar>
      <Button startIcon={<FileDownloadIcon />} label='Все' onClick={() => downloadExport('full')} disabled={loading} />
      <Button startIcon={<FileDownloadIcon />} label='Стационар' onClick={() => downloadExport('stationary')} disabled={loading} />
      <Button startIcon={<FileDownloadIcon />} label='Амбулатория' onClick={() => downloadExport('ambulatory')} disabled={loading} />
    </TopToolbar>
  )
}


export const SurveyList = () => (
  <List actions={<SurveyShowActions />}>
    <Datagrid rowClick='show'>
      <NumberField source='weight' />
      <NumberField source='systolic' />
      <NumberField source='diastolic' />
      <NumberField source='heart_rate' />
      <TextField source='diuretic_type' />
      <NumberField source='diuretic_dose' />
      <TextField source='id' />
      <ReferenceField source='patient_id' reference='patients' />
      <DateField source='date_added' />
      <ArrayField source='answers'><SingleFieldList><ChipField source='question_id' /></SingleFieldList></ArrayField>
    </Datagrid>
  </List>
)

export const SurveyShow = () => (
  <Show>
    <SimpleShowLayout>
      <DateField source='date_added' />
      <NumberField source='weight' />
      <NumberField source='systolic' />
      <NumberField source='diastolic' />
      <NumberField source='heart_rate' />
      <TextField source='diuretic_type' />
      <NumberField source='diuretic_dose' />
      <ReferenceField source='patient_id' reference='patients' link='show' />
      <ArrayField source='answers'>
        <Datagrid bulkActionButtons={false}>
          <ReferenceField source='question_id' reference='survey_questions' link='show' />
          <NumberField source='value' />
        </Datagrid>
      </ArrayField>
    </SimpleShowLayout>
  </Show>
)
