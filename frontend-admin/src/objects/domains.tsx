import { ArrayField, ChipField, Datagrid, List, SingleFieldList, TextField, Edit, SimpleForm, TextInput, NumberField, Show, SimpleShowLayout, ReferenceArrayInput, AutocompleteArrayInput, useEditContext, Create } from 'react-admin'

export const SurveyDomainList = () => (
  <List>
    <Datagrid rowClick='show'>
      <TextField source='name' />
      <ArrayField source='questions'>
        <SingleFieldList>
          <ChipField source='position' />
        </SingleFieldList>
      </ArrayField>
    </Datagrid>
  </List>
)

const questions_to_question_ids = (questions) => {
  // If it is already an array of ids, return it
  if (questions.length > 0 && typeof questions[0] === 'number') {
    return questions
  }
  const question_ids = []
  for (let i = 0; i < questions.length; i++) {
    question_ids.push(questions[i].id)
  }
  return question_ids
}

export const SurveyDomainEdit = () => {
  const { record } = useEditContext()
  console.log(record)
  return (
    <Edit>
      <SurveyDomainEditForm />
    </Edit>
  )
}

const SurveyDomainEditForm = () => {
  const { record } = useEditContext()
  console.info(record)
  console.info(questions_to_question_ids(record.questions))
  const questions = questions_to_question_ids(record.questions)
  record.questions = questions
  return (
    <SimpleForm>
      <TextInput source='name' />
      <TextInput source='name_en' />
      <ReferenceArrayInput
        source='questions'
        reference='survey_questions'
        sort={{ field: 'position', order: 'ASC' }}
      >
        <AutocompleteArrayInput
          defaultValue={questions}
          label='Вопросы'
          fullWidth
          optionText={(choice) => {
            return '№' + choice.position + ' ' + choice.text
          }}
        />
      </ReferenceArrayInput>
    </SimpleForm>
  )
}

export const SurveyDomainCreate = () => (
  <Create>
    <SimpleForm>
      <TextInput source='name' />
      <TextInput source='name_en' />
      <ReferenceArrayInput
        source='questions'
        reference='survey_questions'
        sort={{ field: 'position', order: 'ASC' }}
      >
        <AutocompleteArrayInput
          label='Вопросы'
          fullWidth
          optionText={(choice) => {
            return '№' + choice.position + ' ' + choice.text
          }}
        />
      </ReferenceArrayInput>
    </SimpleForm>
  </Create>
)

export const SurveyDomainShow = () => (
  <Show>
    <SimpleShowLayout>
      <TextField source='name' />
      <TextField source='name_en' />
      <ArrayField source='questions'>
        <Datagrid bulkActionButtons={false}>
          <NumberField source='position' />
          <TextField source='text' />
          <TextField source='exported_column_name' />
        </Datagrid>
      </ArrayField>
    </SimpleShowLayout>
  </Show>
)
