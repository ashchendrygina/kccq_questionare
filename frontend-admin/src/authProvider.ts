import { AuthProvider } from 'react-admin'
import axios from 'axios'

// The API uses OAuth2 authentication. You must pass the token in the Authorization header, the type must be Bearer.
// Available endpoints are:
// - GET /api/v1/users/me: returns the current user
// - GET /api/v1/login/access-token: returns a new access token
// - GET /api/v1/login/test-token: returns 200 if the access token is valid

export const apiUrl = import.meta.env.VITE_BASE_API_URL

const authProvider: AuthProvider = {
  login: async ({ username, password }) => {
    const params = new URLSearchParams()
    params.append('username', username)
    params.append('password', password)

    const response = await axios.post(`${apiUrl}/login/access-token`, params)
    console.log(response)
    if (response.status < 200 || response.status >= 300) {
      throw new Error(response.statusText)
    }
    const token = response.data.access_token
    console.log(token)
    localStorage.setItem('token', token)

    const userInfoResponse = await axios.get(`${apiUrl}/users/me`, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    const userInfo = await userInfoResponse.data
    localStorage.setItem('role', userInfo.is_superuser ? 'admin' : 'user')
  },
  logout: async () => {
    localStorage.removeItem('token')
    return await Promise.resolve()
  },
  checkError: async ({ status }) => {
    if (status === 401 || status === 403) {
      localStorage.removeItem('token')
      return await Promise.reject()
    }
    return await Promise.resolve()
  },
  checkAuth: async () => {
    return localStorage.getItem('token')
      ? await Promise.resolve()
      : await Promise.reject()
  },
  getPermissions: async () => {
    const role = localStorage.getItem('role')
    return role ? await Promise.resolve(role) : await Promise.reject()
  },
  getIdentity: async () => {
    const token = localStorage.getItem('token')
    const response = await axios.get(`${apiUrl}/users/me`, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    const json = await response.data
    return ({ id: json.id, fullName: json.full_name, email: json.email })
  }
}

export default authProvider
