<script setup lang="ts">
import { useRouter } from 'vue-router'
import { Sparkles, User, Home } from 'lucide-vue-next'

const router = useRouter()

const tabs = [
  { name: '首页', icon: Home, path: '/' },
  { name: '取名', icon: Sparkles, path: '/name' },
  { name: '我的', icon: User, path: '/profile' },
]

const navigateTo = (path: string) => {
  router.push(path)
}
</script>

<template>
  <nav class="fixed bottom-0 left-0 right-0 bg-white border-t shadow-lg z-40 lg:hidden">
    <div class="flex items-center justify-around py-2">
      <button
        v-for="tab in tabs"
        :key="tab.path"
        @click="navigateTo(tab.path)"
        class="flex flex-col items-center px-6 py-2 transition-all duration-200"
        :class="[
          $route.path === tab.path 
            ? 'text-blue-600' 
            : 'text-gray-400 hover:text-gray-600'
        ]"
      >
        <component 
          :is="tab.icon" 
          class="w-6 h-6 mb-1 transition-transform duration-200"
          :class="{ 'scale-110': $route.path === tab.path }"
        />
        <span class="text-xs font-medium">{{ tab.name }}</span>
      </button>
    </div>
  </nav>
</template>
