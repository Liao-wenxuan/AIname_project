<script setup lang="ts">
import Sidebar from './Sidebar.vue'
import TabBar from './TabBar.vue'

defineProps<{
  title: string
}>()
</script>

<template>
  <div class="min-h-screen bg-gray-50">
    <Sidebar />
    <main class="lg:ml-64 min-h-screen pb-16 lg:pb-0 flex flex-col">
      <header class="bg-white shadow-sm border-b">
        <div class="px-6 py-4 text-center">
          <h1 class="text-xl font-bold text-gray-800">{{ title }}</h1>
        </div>
      </header>
      <div class="flex-1 flex items-center justify-center p-6">
        <div class="w-full max-w-4xl">
          <slot />
        </div>
      </div>
    </main>
    <TabBar />
  </div>
</template>
