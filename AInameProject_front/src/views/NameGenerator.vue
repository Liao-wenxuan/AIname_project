<script setup lang="ts">
import { ref } from 'vue'
import { nameService } from '../services/nameService'
import { showToast } from '../utils/toast'
import { Sparkles, RotateCcw, Copy, Check, BookOpen, MessageCircle } from 'lucide-vue-next'
import { Button, Field, CellGroup } from 'vant'
import type { NameSchema } from '../types'
import AppLayout from '../components/Layout/AppLayout.vue'

const surname = ref('')
const gender = ref<'不限' | '男' | '女'>('不限')
const length = ref<'不限' | '单字' | '两字'>('不限')
const other = ref('')
const exclude = ref('')

const loading = ref(false)
const names = ref<NameSchema[]>([])
const copiedIndex = ref<number | null>(null)

const genderOptions = [
  { value: '不限', label: '不限' },
  { value: '男', label: '男' },
  { value: '女', label: '女' },
]

const lengthOptions = [
  { value: '不限', label: '不限' },
  { value: '单字', label: '单字' },
  { value: '两字', label: '两字' },
]

const generateNames = async () => {
  if (!surname.value) {
    showToast('请输入姓氏', 'warning')
    return
  }

  loading.value = true
  names.value = []

  try {
    const excludeList = exclude.value.split(/[,，、\s]+/).filter(Boolean)
    
    const result = await nameService.generate({
      surname: surname.value,
      gender: gender.value,
      length: length.value,
      other: other.value,
      exclude: excludeList,
    })

    names.value = result.names
    
    if (names.value.length === 0) {
      showToast('未能生成合适的名字，请尝试调整参数', 'warning')
    }
  } catch (error: any) {
    const message = error.response?.data?.detail || '生成名字失败'
    showToast(message, 'error')
  } finally {
    loading.value = false
  }
}

const copyName = async (name: string, index: number) => {
  try {
    await navigator.clipboard.writeText(name)
    copiedIndex.value = index
    showToast('已复制', 'success')
    setTimeout(() => {
      copiedIndex.value = null
    }, 2000)
  } catch {
    showToast('复制失败', 'error')
  }
}

const resetForm = () => {
  surname.value = ''
  gender.value = '不限'
  length.value = '不限'
  other.value = ''
  exclude.value = ''
  names.value = []
}
</script>

<template>
  <AppLayout title="AI智能取名">
    <div class="space-y-6">
      <div class="bg-gradient-to-r from-purple-500 to-pink-600 rounded-2xl p-6 text-white shadow-lg">
        <div class="flex items-center space-x-3 mb-2">
          <Sparkles class="w-8 h-8" />
          <h2 class="text-xl font-bold">AI 智能取名</h2>
        </div>
        <p class="text-purple-100">
          基于深度学习技术，结合中华传统文化，为您的宝宝取一个寓意深远、朗朗上口的好名字
        </p>
      </div>

      <div class="bg-white rounded-xl shadow-md p-6">
        <CellGroup inset class="space-y-4">
          <Field
            v-model="surname"
            label="姓氏"
            placeholder="请输入姓氏"
            required
            class="rounded-xl"
          />

          <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
            <div class="flex-1">
              <label class="block text-sm font-medium text-gray-700 mb-2">性别偏好</label>
              <div class="flex space-x-2">
                <button
                  v-for="option in genderOptions"
                  :key="option.value"
                  @click="gender = option.value as any"
                  class="flex-1 py-3 px-4 rounded-xl text-sm font-medium transition-all duration-200"
                  :class="[
                    gender === option.value
                      ? 'bg-purple-500 text-white shadow-md'
                      : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
                  ]"
                >
                  {{ option.label }}
                </button>
              </div>
            </div>

            <div class="flex-1">
              <label class="block text-sm font-medium text-gray-700 mb-2">名字字数</label>
              <div class="flex space-x-2">
                <button
                  v-for="option in lengthOptions"
                  :key="option.value"
                  @click="length = option.value as any"
                  class="flex-1 py-3 px-4 rounded-xl text-sm font-medium transition-all duration-200"
                  :class="[
                    length === option.value
                      ? 'bg-purple-500 text-white shadow-md'
                      : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
                  ]"
                >
                  {{ option.label }}
                </button>
              </div>
            </div>
          </div>

          <Field
            v-model="other"
            label="其他要求"
            placeholder="如：儒雅、大气、清新、古典等风格要求"
            class="rounded-xl"
          />

          <Field
            v-model="exclude"
            label="排除名字"
            placeholder="多个名字用逗号或顿号分隔"
            class="rounded-xl"
          />
        </CellGroup>

        <div class="mt-6 flex space-x-4">
          <Button
            type="default"
            block
            @click="resetForm"
            class="flex-1 h-12 rounded-xl"
          >
            <RotateCcw class="w-5 h-5 mr-2" />
            重置
          </Button>
          <Button
            type="primary"
            block
            :loading="loading"
            @click="generateNames"
            class="flex-1 h-12 rounded-xl bg-gradient-to-r from-purple-500 to-pink-600"
          >
            <Sparkles class="w-5 h-5 mr-2" />
            {{ loading ? '生成中...' : '生成名字' }}
          </Button>
        </div>
      </div>

      <div v-if="names.length > 0" class="space-y-4">
        <h3 class="text-lg font-bold text-gray-800">生成结果</h3>
        
        <div
          v-for="(item, index) in names"
          :key="index"
          class="bg-white rounded-xl shadow-md p-6 transform transition-all duration-300 hover:shadow-xl hover:-translate-y-1"
          :style="{ animationDelay: `${index * 100}ms` }"
        >
          <div class="flex items-start justify-between">
            <div class="flex-1">
              <div class="flex items-center space-x-3">
                <span class="text-3xl font-bold text-purple-600">{{ item.name }}</span>
                <button
                  @click="copyName(item.name, index)"
                  class="p-2 hover:bg-gray-100 rounded-lg transition-colors"
                >
                  <Check v-if="copiedIndex === index" class="w-5 h-5 text-green-500" />
                  <Copy v-else class="w-5 h-5 text-gray-400" />
                </button>
              </div>
              
              <div class="mt-4 space-y-3">
                <div class="flex items-start space-x-2">
                  <BookOpen class="w-5 h-5 text-blue-500 flex-shrink-0 mt-0.5" />
                  <div>
                    <p class="text-sm font-medium text-gray-500">出处</p>
                    <p class="text-gray-800">{{ item.reference || '暂无' }}</p>
                  </div>
                </div>
                
                <div class="flex items-start space-x-2">
                  <MessageCircle class="w-5 h-5 text-green-500 flex-shrink-0 mt-0.5" />
                  <div>
                    <p class="text-sm font-medium text-gray-500">寓意</p>
                    <p class="text-gray-800">{{ item.moral || '暂无' }}</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </AppLayout>
</template>
