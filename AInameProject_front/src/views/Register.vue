<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { authService } from '../services/authService'
import { showToast } from '../utils/toast'
import { Button, CellGroup, Field } from 'vant'

const router = useRouter()

const email = ref('')
const username = ref('')
const password = ref('')
const confirmPassword = ref('')
const code = ref('')
const showPassword = ref(false)
const showConfirmPassword = ref(false)
const loading = ref(false)
const codeButtonText = ref('获取验证码')
const codeButtonDisabled = ref(false)
const codeLoading = ref(false)
const countdown = ref(0)

const getCode = async () => {
  if (!email.value) {
    showToast('请先输入邮箱', 'warning')
    return
  }
  
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  if (!emailRegex.test(email.value)) {
    showToast('请输入有效的邮箱地址', 'warning')
    return
  }

  codeButtonDisabled.value = true
  codeLoading.value = true
  
  try {
    await authService.getCode(email.value)
    showToast('验证码已发送', 'success')
    
    countdown.value = 60
    codeButtonText.value = `${countdown.value}s`
    
    const timer = setInterval(() => {
      countdown.value--
      if (countdown.value <= 0) {
        clearInterval(timer)
        codeButtonText.value = '获取验证码'
        codeButtonDisabled.value = false
      } else {
        codeButtonText.value = `${countdown.value}s`
      }
    }, 1000)
  } catch (error: any) {
    const message = error.response?.data?.detail || '发送验证码失败'
    showToast(message, 'error')
    codeButtonDisabled.value = false
  } finally {
    codeLoading.value = false
  }
}

const handleRegister = async () => {
  if (!email.value || !username.value || !password.value || !confirmPassword.value || !code.value) {
    showToast('请填写所有字段', 'warning')
    return
  }

  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  if (!emailRegex.test(email.value)) {
    showToast('请输入有效的邮箱地址', 'warning')
    return
  }

  if (password.value.length < 6) {
    showToast('密码长度至少为6位', 'warning')
    return
  }

  if (password.value !== confirmPassword.value) {
    showToast('两次输入的密码不一致', 'warning')
    return
  }

  loading.value = true
  
  try {
    await authService.register({
      email: email.value,
      username: username.value,
      password: password.value,
      confirm_password: confirmPassword.value,
      code: code.value,
    })
    
    showToast('注册成功，即将跳转登录', 'success')
    setTimeout(() => {
      router.push('/login')
    }, 1500)
  } catch (error: any) {
    const message = error.response?.data?.detail || '注册失败'
    showToast(message, 'error')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="min-h-screen bg-gradient-to-br from-purple-50 to-pink-100 flex items-center justify-center p-4">
    <div class="w-full max-w-md">
      <div class="bg-white rounded-2xl shadow-xl p-6 md:p-8 transform transition-all duration-300 hover:shadow-2xl">
        <div class="text-center mb-8">
          <div class="w-16 h-16 bg-gradient-to-r from-purple-500 to-pink-600 rounded-full flex items-center justify-center mx-auto mb-4 shadow-lg">
            <span class="text-white text-2xl font-bold">R</span>
          </div>
          <h1 class="text-2xl font-bold text-gray-800">AI姓名生成</h1>
          <p class="text-gray-500 mt-2">创建您的账户</p>
        </div>

        <form @submit.prevent="handleRegister">
          <CellGroup inset class="mb-4">
            <Field
              v-model="username"
              label="用户名"
              placeholder="请输入用户名"
              class="rounded-lg"
            />
            <Field
              v-model="email"
              label="邮箱"
              placeholder="请输入邮箱地址"
              class="rounded-lg"
            />
          </CellGroup>
          
          <div class="flex gap-3 mb-4 px-3">
            <Field
              v-model="code"
              label="验证码"
              placeholder="请输入验证码"
              class="rounded-lg flex-1"
            />
            <Button
              type="primary"
              :loading="codeLoading"
              :disabled="codeButtonDisabled"
              @click="getCode"
              class="h-11 px-4 rounded-lg bg-gradient-to-r from-purple-500 to-pink-600 hover:from-purple-600 hover:to-pink-700 transition-all duration-300"
            >
              {{ codeButtonText }}
            </Button>
          </div>
          
          <CellGroup inset class="mb-4">
            <Field
              v-model="password"
              type="password"
              label="密码"
              placeholder="请输入密码"
              :right-icon="showPassword ? 'eye-o' : 'eye'"
              @click-right-icon="showPassword = !showPassword"
              class="rounded-lg"
            />
            <Field
              v-model="confirmPassword"
              type="password"
              label="确认密码"
              placeholder="请再次输入密码"
              :right-icon="showConfirmPassword ? 'eye-o' : 'eye'"
              @click-right-icon="showConfirmPassword = !showConfirmPassword"
              class="rounded-lg"
            />
          </CellGroup>

          <Button
            type="primary"
            block
            :loading="loading"
            @click="handleRegister"
            class="h-12 rounded-xl text-base font-medium bg-gradient-to-r from-purple-500 to-pink-600 hover:from-purple-600 hover:to-pink-700 transition-all duration-300 shadow-lg"
          >
            注册
          </Button>
        </form>

        <div class="mt-6 text-center">
          <span class="text-gray-500">已有账户？</span>
          <button
            @click="router.push('/login')"
            class="ml-2 text-purple-600 hover:text-purple-700 font-medium transition-colors duration-200"
          >
            立即登录
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
