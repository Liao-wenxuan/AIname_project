import request from '../utils/request'
import type { LoginIn, LoginOut, RegisterIn, ResponseOut } from '../types'

export const authService = {
  getCode: async (email: string): Promise<ResponseOut> => {
    return await request.get('/auth/code', { params: { email } })
  },

  login: async (data: LoginIn): Promise<LoginOut> => {
    return await request.post('/auth/login', data)
  },

  register: async (data: RegisterIn): Promise<ResponseOut> => {
    return await request.post('/auth/register', data)
  },
}
