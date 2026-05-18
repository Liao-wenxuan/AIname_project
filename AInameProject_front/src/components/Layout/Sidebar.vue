<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../../stores/auth'
import { showToast } from '../../utils/toast'
import { 
  LayoutDashboard, 
  Users, 
  Sparkles, 
  LogOut,
  Menu,
  X,
  User
} from 'lucide-vue-next'

const router = useRouter()
const authStore = useAuthStore()
const mobileMenuOpen = ref(false)

const menuItems = [
  { name: '仪表盘', icon: LayoutDashboard, path: '/' },
  { name: 'AI取名', icon: Sparkles, path: '/name' },
  { name: '用户管理', icon: Users, path: '/users' },
]

const handleLogout = () => {
  authStore.clearAuth()
  showToast('已退出登录', 'success')
  router.push('/login')
}

const navigateTo = (path: string) => {
  router.push(path)
  mobileMenuOpen.value = false
}
</script>

<template>
  <div class="fixed inset-0 z-50 lg:hidden" v-if="mobileMenuOpen" @click="mobileMenuOpen = false">
    <div class="absolute inset-0 bg-black/50"></div>
  </div>

  <aside
    class="fixed top-0 left-0 h-screen w-64 bg-white shadow-lg z-50 transition-all duration-300 flex flex-col lg:translate-x-0"
    :class="[
      mobileMenuOpen ? 'translate-x-0' : '-translate-x-full'
    ]"
  >
    <div class="p-4 border-b flex items-center justify-between">
      <div class="flex items-center space-x-3">
        <div class="w-10 h-10 bg-gradient-to-r from-blue-500 to-indigo-600 rounded-lg flex items-center justify-center">
          <span class="text-white font-bold text-lg">A</span>
        </div>
        <span class="font-bold text-gray-800">AI取名</span>
      </div>
      <button 
        @click="mobileMenuOpen = false" 
        class="p-1 hover:bg-gray-100 rounded-lg transition-colors"
      >
        <X class="w-6 h-6 text-gray-600" />
      </button>
    </div>

    <div class="flex-1 p-4 overflow-y-auto">
      <nav class="space-y-2">
        <button
          v-for="item in menuItems"
          :key="item.path"
          @click="navigateTo(item.path)"
          class="w-full flex items-center space-x-3 px-4 py-3 rounded-xl transition-all duration-200"
          :class="[
            $route.path === item.path 
              ? 'bg-blue-50 text-blue-600 shadow-md' 
              : 'text-gray-600 hover:bg-gray-50 hover:text-gray-900'
          ]"
        >
          <component :is="item.icon" class="w-5 h-5 flex-shrink-0" />
          <span class="font-medium">{{ item.name }}</span>
        </button>
      </nav>
    </div>

    <div class="p-4 border-t">
      <div class="flex items-center space-x-3 mb-4">
        <div class="w-10 h-10 bg-gray-100 rounded-full flex items-center justify-center">
          <User class="w-5 h-5 text-gray-500" />
        </div>
        <div>
          <p class="font-medium text-gray-800 text-sm">{{ authStore.user?.username }}</p>
          <p class="text-xs text-gray-500">{{ authStore.user?.email }}</p>
        </div>
      </div>
      <button
        @click="handleLogout"
        class="w-full flex items-center space-x-3 px-4 py-3 rounded-xl text-red-500 hover:bg-red-50 transition-all duration-200"
      >
        <LogOut class="w-5 h-5 flex-shrink-0" />
        <span class="font-medium">退出登录</span>
      </button>
    </div>
  </aside>

  <button
    @click="mobileMenuOpen = true"
    class="lg:hidden fixed top-4 left-4 z-40 p-2 bg-white rounded-lg shadow-md"
  >
    <Menu class="w-6 h-6 text-gray-600" />
  </button>
</template>
