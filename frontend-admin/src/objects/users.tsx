import { BooleanInput, Edit, SimpleForm, TextInput, List, SimpleList, Create, usePermissions, PasswordInput } from 'react-admin'

export const UserEdit = () => {
  const { permissions } = usePermissions()
  if (permissions === 'admin') {
    return (
      <Edit>
        <SimpleForm>
          <TextInput source='id' disabled />
          <TextInput source='full_name' label='Полное имя' />
          <TextInput source='email' />
          <PasswordInput source='password' label='Сменить пароль' />
          <BooleanInput source='is_active' label='Пользователь активен' />
          <BooleanInput source='is_superuser' label='Администратор' />
        </SimpleForm>
      </Edit>
    )
  } else {
    return (
      <Edit>
        <SimpleForm>
          <TextInput disabled source='id' />
          <TextInput disabled source='full_name' label='Полное имя' />
          <TextInput disabled source='email' />
          <BooleanInput disabled source='is_active' label='Пользователь активен' />
        </SimpleForm>
      </Edit>
    )
  }
}

export const UserList = () => (
  <List>
    <SimpleList
      primaryText={record => record.full_name}
      secondaryText={record => record.email}
      tertiaryText={record => record.is_superuser ? 'Администратор' : 'Пользователь'}
    />
  </List>
)

export const UserCreate = () => (
  <Create>
    <SimpleForm>
      <TextInput required source='full_name' label='Полное имя' />
      <TextInput required source='email' />
      <PasswordInput required source='password' label='Пароль' />
      <BooleanInput source='is_active' label='Пользователь активен' defaultValue />
      <BooleanInput source='is_superuser' label='Администратор' />
    </SimpleForm>
  </Create>
)
