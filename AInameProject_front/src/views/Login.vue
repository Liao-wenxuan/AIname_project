<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { authService } from '../services/authService'
import { showToast } from '../utils/toast'
import { Button, CellGroup, Field } from 'vant'

const router = useRouter()
const authStore = useAuthStore()

const email = ref('')
const password = ref('')
const showPassword = ref(false)
const loading = ref(false)

const handleLogin = async () => {
  if (!email.value || !password.value) {
    showToast('请填写邮箱和密码', 'warning')
    return
  }

  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  if (!emailRegex.test(email.value)) {
    showToast('请输入有效的邮箱地址', 'warning')
    return
  }

  loading.value = true
  try {
    const result = await authService.login({
      email: email.value,
      password: password.value,
    })
    authStore.setAuth(result.user, result.token)
    showToast('登录成功', 'success')
    setTimeout(() => {
      router.push('/')
    }, 1000)
  } catch (error: any) {
    const message = error.response?.data?.detail || '登录失败，请检查邮箱和密码'
    showToast(message, 'error')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center p-4">
    <div class="w-full max-w-md">
      <div class="bg-white rounded-2xl shadow-xl p-6 md:p-8 transform transition-all duration-300 hover:shadow-2xl">
        <div class="text-center mb-8">
          <div class="w-16 h-16 bg-gradient-to-r from-blue-500 to-indigo-600 rounded-full flex items-center justify-center mx-auto mb-4 shadow-lg">
            <span class="text-white text-2xl font-bold">A</span>
          </div>
          <h1 class="text-2xl font-bold text-gray-800">AI姓名生成</h1>
          <p class="text-gray-500 mt-2">登录您的账户</p>
        </div>

        <form @submit.prevent="handleLogin">
          <CellGroup inset class="mb-6">
            <Field
              v-model="email"
              label="邮箱"
              placeholder="请输入邮箱地址"
              class="rounded-lg"
            />
            <Field
              v-model="password"
              type="password"
              label="密码"
              placeholder="请输入密码"
              :right-icon="showPassword ? 'eye-o' : 'eye'"
              @click-right-icon="showPassword = !showPassword"
              class="rounded-lg"
            />
          </CellGroup>

          <Button
            type="primary"
            block
            :loading="loading"
            @click="handleLogin"
            class="h-12 rounded-xl text-base font-medium bg-gradient-to-r from-blue-500 to-indigo-600 hover:from-blue-600 hover:to-indigo-700 transition-all duration-300 shadow-lg"
          >
            登录
          </Button>
        </form>

        <div class="mt-6 text-center">
          <span class="text-gray-500">还没有账户？</span>
          <button
            @click="router.push('/register')"
            class="ml-2 text-blue-600 hover:text-blue-700 font-medium transition-colors duration-200"
          >
            立即注册
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
