<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { showToast } from '../utils/toast'
import { userService } from '../services/userService'
import { User, Mail, Calendar, Settings, HelpCircle, LogOut, Edit3, AlertTriangle } from 'lucide-vue-next'
import AppLayout from '../components/Layout/AppLayout.vue'
import { Popup as VanPopup, Form as VanForm, Field as VanField, Button as VanButton, showDialog } from 'vant'

const authStore = useAuthStore()
const router = useRouter()

const showEditModal = ref(false)
const editLoading = ref(false)
const deleteLoading = ref(false)
const editForm = ref({
  username: '',
  email: ''
})

const handleLogout = () => {
  authStore.clearAuth()
  showToast('已退出登录', 'success')
  router.push('/login')
}

const handleDeleteAccount = async () => {
  if (!authStore.user?.id) {
    showToast('无法获取用户信息', 'error')
    return
  }
  
  try {
    await showDialog({
      title: '注销账户',
      message: '确定要注销您的账户吗？此操作不可恢复！',
      confirmButtonText: '确认注销',
      confirmButtonColor: '#ef4444',
    })
    
    deleteLoading.value = true
    try {
      await userService.delete(authStore.user.id)
      showToast('账户已注销', 'success')
    } catch (error: any) {
      console.error('Delete account error:', error)
      showToast('服务器删除失败，已清除本地登录状态', 'warning')
    }
    
    authStore.clearAuth()
    setTimeout(() => {
      router.replace('/login')
    }, 1000)
  } catch {
    return
  } finally {
    deleteLoading.value = false
  }
}

const openEditModal = () => {
  editForm.value = {
    username: authStore.user?.username || '',
    email: authStore.user?.email || ''
  }
  showEditModal.value = true
}

const handleEditSubmit = async () => {
  editLoading.value = true
  try {
    await userService.update(authStore.user?.id || 0, editForm.value)
    showToast('修改成功', 'success')
    showEditModal.value = false
    if (authStore.user) {
      authStore.user = {
        ...authStore.user,
        username: editForm.value.username,
        email: editForm.value.email
      }
      
      const currentUser = JSON.parse(localStorage.getItem('user') || '{}')
      localStorage.setItem('user', JSON.stringify({
        ...currentUser,
        username: editForm.value.username,
        email: editForm.value.email
      }))
    }
  } catch (error) {
    showToast('修改失败', 'error')
  } finally {
    editLoading.value = false
  }
}

const formatDate = (dateStr: string): string => {
  const date = new Date(dateStr)
  const year = date.getFullYear()
  const month = date.getMonth() + 1
  const day = date.getDate()
  return `${year}年${month}月${day}日`
}

const menuItems = [
  { name: '账户设置', icon: Settings, action: () => showToast('设置功能开发中', 'warning') },
  { name: '帮助中心', icon: HelpCircle, action: () => showToast('帮助中心开发中', 'warning') },
]
</script>

<template>
  <AppLayout title="个人主页">
    <div class="space-y-6">
      <div class="bg-gradient-to-r from-blue-500 to-indigo-600 rounded-2xl p-6 text-white shadow-lg">
        <div class="flex items-center space-x-4">
          <div class="w-20 h-20 bg-white/20 rounded-full flex items-center justify-center">
            <User class="w-10 h-10" />
          </div>
          <div>
            <h2 class="text-2xl font-bold">{{ authStore.user?.username }}</h2>
            <p class="text-blue-100">{{ authStore.user?.email }}</p>
          </div>
          <button @click="openEditModal" class="ml-auto p-2 bg-white/20 rounded-lg hover:bg-white/30 transition-colors">
            <Edit3 class="w-5 h-5" />
          </button>
        </div>
      </div>

      <div class="bg-white rounded-xl p-6 shadow-md">
        <h3 class="font-bold text-gray-800 mb-4">基本信息</h3>
        <div class="space-y-4">
          <div class="flex items-center space-x-4">
            <div class="w-10 h-10 bg-blue-100 rounded-lg flex items-center justify-center">
              <Mail class="w-5 h-5 text-blue-500" />
            </div>
            <div>
              <p class="text-sm text-gray-500">邮箱</p>
              <p class="font-medium text-gray-800">{{ authStore.user?.email }}</p>
            </div>
          </div>
          <div class="flex items-center space-x-4">
            <div class="w-10 h-10 bg-green-100 rounded-lg flex items-center justify-center">
              <User class="w-5 h-5 text-green-500" />
            </div>
            <div>
              <p class="text-sm text-gray-500">用户名</p>
              <p class="font-medium text-gray-800">{{ authStore.user?.username }}</p>
            </div>
          </div>
          <div class="flex items-center space-x-4">
            <div class="w-10 h-10 bg-purple-100 rounded-lg flex items-center justify-center">
              <Calendar class="w-5 h-5 text-purple-500" />
            </div>
            <div>
              <p class="text-sm text-gray-500">注册时间</p>
              <p class="font-medium text-gray-800">{{ authStore.user?.created_at ? formatDate(authStore.user.created_at) : '暂无' }}</p>
            </div>
          </div>
        </div>
      </div>

      <div class="bg-white rounded-xl shadow-md overflow-hidden">
        <button
          v-for="item in menuItems"
          :key="item.name"
          @click="item.action"
          class="w-full flex items-center space-x-4 px-6 py-4 hover:bg-gray-50 transition-colors border-b last:border-b-0"
        >
          <div class="w-10 h-10 bg-gray-100 rounded-lg flex items-center justify-center">
            <component :is="item.icon" class="w-5 h-5 text-gray-600" />
          </div>
          <span class="font-medium text-gray-800">{{ item.name }}</span>
        </button>
      </div>

      <button
        @click="handleLogout"
        class="w-full bg-red-50 text-red-500 rounded-xl px-6 py-4 font-medium hover:bg-red-100 transition-colors flex items-center justify-center space-x-2"
      >
        <LogOut class="w-5 h-5" />
        <span>退出登录</span>
      </button>

      <button
        @click="handleDeleteAccount"
        :loading="deleteLoading"
        class="w-full bg-white text-red-600 border-2 border-red-200 rounded-xl px-6 py-4 font-medium hover:bg-red-50 hover:border-red-300 transition-colors flex items-center justify-center space-x-2"
      >
        <AlertTriangle class="w-5 h-5" />
        <span>注销账户</span>
      </button>
    </div>

    <VanPopup v-model:show="showEditModal" position="bottom" :style="{ height: '50%' }">
      <div class="p-6">
        <h3 class="text-lg font-bold text-center mb-6">编辑个人信息</h3>
        <VanForm @submit="handleEditSubmit">
          <VanField
            v-model="editForm.username"
            label="用户名"
            placeholder="请输入用户名"
            class="mb-4"
          />
          <VanField
            v-model="editForm.email"
            label="邮箱"
            placeholder="请输入邮箱"
            class="mb-6"
          />
          <div class="flex space-x-4">
            <VanButton type="default" block @click="showEditModal = false">取消</VanButton>
            <VanButton type="primary" block native-type="submit" :loading="editLoading">保存</VanButton>
          </div>
        </VanForm>
      </div>
    </VanPopup>
  </AppLayout>
</template>
