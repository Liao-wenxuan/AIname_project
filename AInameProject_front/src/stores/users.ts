import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { User, UserCreate, UserUpdate } from '../types'
import { userService } from '../services/userService'

export const useUsersStore = defineStore('users', () => {
  const users = ref<User[]>([])
  const loading = ref(false)
  const error = ref<string | null>(null)

  const fetchUsers = async () => {
    loading.value = true
    error.value = null
    try {
      users.value = await userService.getAll()
    } catch (e) {
      error.value = '获取用户列表失败'
    } finally {
      loading.value = false
    }
  }

  const getUserById = (id: number) => {
    return users.value.find(u => u.id === id)
  }

  const addUser = async (data: UserCreate) => {
    loading.value = true
    error.value = null
    try {
      const newUser = await userService.create(data)
      users.value.push(newUser)
      return newUser
    } catch (e) {
      error.value = '创建用户失败'
      throw e
    } finally {
      loading.value = false
    }
  }

  const updateUser = async (id: number, data: UserUpdate) => {
    loading.value = true
    error.value = null
    try {
      const updatedUser = await userService.update(id, data)
      const index = users.value.findIndex(u => u.id === id)
      if (index !== -1) {
        users.value[index] = updatedUser
      }
      return updatedUser
    } catch (e) {
      error.value = '更新用户失败'
      throw e
    } finally {
      loading.value = false
    }
  }

  const removeUser = async (id: number) => {
    loading.value = true
    error.value = null
    try {
      await userService.delete(id)
      users.value = users.value.filter(u => u.id !== id)
    } catch (e) {
      error.value = '删除用户失败'
      throw e
    } finally {
      loading.value = false
    }
  }

  return {
    users,
    loading,
    error,
    fetchUsers,
    getUserById,
    addUser,
    updateUser,
    removeUser,
  }
})
