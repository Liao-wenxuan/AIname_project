import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { Book, BookCreate, BookUpdate } from '../types'
import { bookService } from '../services/bookService'

export const useBooksStore = defineStore('books', () => {
  const books = ref<Book[]>([])
  const loading = ref(false)
  const error = ref<string | null>(null)

  const fetchBooks = async () => {
    loading.value = true
    error.value = null
    try {
      books.value = await bookService.getAll()
    } catch (e) {
      error.value = '获取图书列表失败'
    } finally {
      loading.value = false
    }
  }

  const getBookById = (id: number) => {
    return books.value.find(b => b.id === id)
  }

  const addBook = async (data: BookCreate) => {
    loading.value = true
    error.value = null
    try {
      const newBook = await bookService.create(data)
      books.value.push(newBook)
      return newBook
    } catch (e) {
      error.value = '创建图书失败'
      throw e
    } finally {
      loading.value = false
    }
  }

  const updateBook = async (id: number, data: BookUpdate) => {
    loading.value = true
    error.value = null
    try {
      const updatedBook = await bookService.update(id, data)
      const index = books.value.findIndex(b => b.id === id)
      if (index !== -1) {
        books.value[index] = updatedBook
      }
      return updatedBook
    } catch (e) {
      error.value = '更新图书失败'
      throw e
    } finally {
      loading.value = false
    }
  }

  const removeBook = async (id: number) => {
    loading.value = true
    error.value = null
    try {
      await bookService.delete(id)
      books.value = books.value.filter(b => b.id !== id)
    } catch (e) {
      error.value = '删除图书失败'
      throw e
    } finally {
      loading.value = false
    }
  }

  return {
    books,
    loading,
    error,
    fetchBooks,
    getBookById,
    addBook,
    updateBook,
    removeBook,
  }
})
