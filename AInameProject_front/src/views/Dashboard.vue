<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useAuthStore } from '../stores/auth'
import { useUsersStore } from '../stores/users'
import { showToast } from '../utils/toast'
import { Users, Sparkles, TrendingUp, ArrowRight } from 'lucide-vue-next'
import { useRouter } from 'vue-router'
import AppLayout from '../components/Layout/AppLayout.vue'

const router = useRouter()
const authStore = useAuthStore()
const usersStore = useUsersStore()

const usersCount = ref(0)
const loading = ref(true)

onMounted(async () => {
  try {
    await usersStore.fetchUsers()
    usersCount.value = usersStore.users.length
  } catch (error) {
    showToast('加载数据失败', 'error')
  } finally {
    loading.value = false
  }
})

const stats = [
  {
    title: 'AI取名',
    icon: Sparkles,
    color: 'from-purple-500 to-pink-500',
    action: () => router.push('/name')
  },
  {
    title: '用户管理',
    icon: Users,
    color: 'from-green-500 to-emerald-500',
    count: usersCount,
    action: () => router.push('/users')
  },
  {
    title: '数据统计',
    icon: TrendingUp,
    color: 'from-orange-500 to-amber-500',
    action: () => showToast('统计功能开发中', 'warning')
  },
]
</script>

<template>
  <AppLayout title="仪表盘">
    <div v-if="loading" class="flex justify-center items-center h-64">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
    </div>

    <div v-else class="space-y-6">
      <div class="bg-gradient-to-r from-blue-500 to-indigo-600 rounded-2xl p-6 text-white shadow-lg">
        <h2 class="text-xl font-bold mb-2">欢迎回来，{{ authStore.user?.username }}！</h2>
        <p class="text-blue-100">今天也要为新生命取一个好名字哦~</p>
      </div>

      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
        <button
          v-for="stat in stats"
          :key="stat.title"
          @click="stat.action"
          class="bg-white rounded-xl p-6 shadow-md hover:shadow-xl transition-all duration-300 transform hover:-translate-y-1 text-left group"
        >
          <div class="flex items-center justify-between">
            <div 
              class="w-14 h-14 rounded-xl bg-gradient-to-r flex items-center justify-center"
              :class="stat.color"
            >
              <component :is="stat.icon" class="w-7 h-7 text-white" />
            </div>
            <ArrowRight class="w-5 h-5 text-gray-400 group-hover:text-gray-600 group-hover:translate-x-1 transition-all" />
          </div>
          <h3 class="mt-4 font-bold text-gray-800">{{ stat.title }}</h3>
          <p v-if="stat.count" class="mt-2 text-3xl font-bold text-gray-900">{{ stat.count }}</p>
        </button>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div class="bg-white rounded-xl p-6 shadow-md">
          <h3 class="font-bold text-gray-800 mb-4">快速操作</h3>
          <div class="space-y-3">
            <button
              @click="router.push('/name')"
              class="w-full flex items-center space-x-3 p-4 bg-purple-50 rounded-xl hover:bg-purple-100 transition-colors"
            >
              <Sparkles class="w-6 h-6 text-purple-500" />
              <span class="text-gray-700 font-medium">使用 AI 取名</span>
            </button>
            <button
              @click="router.push('/users')"
              class="w-full flex items-center space-x-3 p-4 bg-green-50 rounded-xl hover:bg-green-100 transition-colors"
            >
              <Users class="w-6 h-6 text-green-500" />
              <span class="text-gray-700 font-medium">管理用户</span>
            </button>
          </div>
        </div>

        <div class="bg-white rounded-xl p-6 shadow-md">
          <h3 class="font-bold text-gray-800 mb-4">最近更新</h3>
          <div class="space-y-4">
            <div class="flex items-center space-x-4 p-3 bg-gray-50 rounded-lg">
              <div class="w-10 h-10 bg-purple-100 rounded-full flex items-center justify-center">
                <Sparkles class="w-5 h-5 text-purple-500" />
              </div>
              <div class="flex-1">
                <p class="font-medium text-gray-800">AI 取名服务</p>
                <p class="text-sm text-gray-500">刚刚更新</p>
              </div>
            </div>
            <div class="flex items-center space-x-4 p-3 bg-gray-50 rounded-lg">
              <div class="w-10 h-10 bg-green-100 rounded-full flex items-center justify-center">
                <Users class="w-5 h-5 text-green-500" />
              </div>
              <div class="flex-1">
                <p class="font-medium text-gray-800">用户管理</p>
                <p class="text-sm text-gray-500">5 分钟前</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </AppLayout>
</template>
