import request from '../utils/request'
import type { Book, BookCreate, BookUpdate } from '../types'

export const bookService = {
  getAll: async (): Promise<Book[]> => {
    return await request.get('/api/books')
  },

  getById: async (id: number): Promise<Book> => {
    return await request.get(`/api/books/${id}`)
  },

  create: async (data: BookCreate): Promise<Book> => {
    return await request.post('/api/books', data)
  },

  update: async (id: number, data: BookUpdate): Promise<Book> => {
    return await request.put(`/api/books/${id}`, data)
  },

  delete: async (id: number): Promise<Book> => {
    return await request.delete(`/api/books/${id}`)
  },
}
