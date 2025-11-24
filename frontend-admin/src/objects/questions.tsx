import { ArrayField, Datagrid, List, TextField, ArrayInput, Edit, SimpleForm, SimpleFormIterator, TextInput, NumberField, Show, SimpleShowLayout, SimpleList, Create } from 'react-admin'

export const SurveyQuestionList = () => (
  <List>
    <SimpleList
      primaryText={record => record.text}
      secondaryText={record => record.exported_column_name}
      tertiaryText={record => record.position}
    />
  </List>
)

export const SurveyQuestionEdit = () => (
  <Edit>
    <SimpleForm>
      <TextInput source='position' />
      <TextInput source='text' fullWidth />
      <TextInput source='text_en' fullWidth />
      <TextInput source='exported_column_name' fullWidth />
      <ArrayInput source='options' label='Варианты ответа, отсортированные по значению от 1'>
        <SimpleFormIterator inline fullWidth>
          <TextInput source='text' fullWidth />
          <TextInput source='text_en' fullWidth />
        </SimpleFormIterator>
      </ArrayInput>
    </SimpleForm>
  </Edit>
)

export const SurveyQuestionCreate = () => (
  <Create>
    <SimpleForm>
      <TextInput source='position' required />
      <TextInput source='text' fullWidth required />
      <TextInput source='text_en' fullWidth required />
      <TextInput source='exported_column_name' fullWidth required />
      <ArrayInput source='options' label='Варианты ответа, отсортированные по значению от 1'>
        <SimpleFormIterator inline fullWidth>
          <TextInput source='text' fullWidth />
          <TextInput source='text_en' fullWidth />
        </SimpleFormIterator>
      </ArrayInput>
    </SimpleForm>
  </Create>
)

export const SurveyQuestionShow = () => (
  <Show>
    <SimpleShowLayout>
      <TextField source='position' />
      <TextField source='text' />
      <TextField source='text_en' />
      <TextField source='exported_column_name' />
      <ArrayField source='options'>
        <Datagrid>
          <TextField source='text' />
          <TextField source='text_en' />
          <NumberField source='value' />
        </Datagrid>
      </ArrayField>
    </SimpleShowLayout>
  </Show>
)
