import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { UserSchema } from '../types'

export const useAuthStore = defineStore('auth', () => {
  const user = ref<UserSchema | null>(null)
  const token = ref<string | null>(null)

  const initAuth = () => {
    const storedUser = localStorage.getItem('user')
    const storedToken = localStorage.getItem('token')
    if (storedUser && storedToken) {
      try {
        user.value = JSON.parse(storedUser)
        token.value = storedToken
      } catch {
        clearAuth()
      }
    }
  }

  const setAuth = (newUser: UserSchema, newToken: string) => {
    user.value = newUser
    token.value = newToken
    localStorage.setItem('user', JSON.stringify(newUser))
    localStorage.setItem('token', newToken)
  }

  const clearAuth = () => {
    user.value = null
    token.value = null
    localStorage.removeItem('user')
    localStorage.removeItem('token')
  }

  const isAuthenticated = () => {
    return !!token.value
  }

  return {
    user,
    token,
    initAuth,
    setAuth,
    clearAuth,
    isAuthenticated,
  }
})
