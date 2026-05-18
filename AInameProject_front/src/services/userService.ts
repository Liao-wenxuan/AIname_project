import request from '../utils/request'
import type { User, UserCreate, UserUpdate } from '../types'

export const userService = {
  getAll: async (): Promise<User[]> => {
    return await request.get('/api/users')
  },

  getById: async (id: number): Promise<User> => {
    return await request.get(`/api/users/${id}`)
  },

  create: async (data: UserCreate): Promise<User> => {
    return await request.post('/api/users', data)
  },

  update: async (id: number, data: UserUpdate): Promise<User> => {
    return await request.put(`/api/users/${id}`, data)
  },

  delete: async (id: number): Promise<User> => {
    return await request.delete(`/api/users/${id}`)
  },
}
