<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useUsersStore } from '../stores/users'
import { showToast } from '../utils/toast'
import { Search, Edit, Trash2, User } from 'lucide-vue-next'
import { Dialog, Field, Switch } from 'vant'
import type { User as UserType, UserUpdate } from '../types'
import AppLayout from '../components/Layout/AppLayout.vue'

const usersStore = useUsersStore()

const searchQuery = ref('')
const showEditModal = ref(false)
const editingUser = ref<UserType | null>(null)

const editingUserData = ref<UserUpdate>({
  username: '',
  email: '',
  full_name: '',
})

const filteredUsers = computed(() => {
  if (!searchQuery.value) return usersStore.users
  const query = searchQuery.value.toLowerCase()
  return usersStore.users.filter(user => 
    user.username.toLowerCase().includes(query) ||
    user.email.toLowerCase().includes(query)
  )
})

onMounted(async () => {
  await usersStore.fetchUsers()
})

const openEditModal = (user: UserType) => {
  editingUser.value = user
  editingUserData.value = {
    username: user.username,
    email: user.email,
    full_name: user.full_name || '',
  }
  showEditModal.value = true
}

const handleEditUser = async () => {
  if (!editingUser.value) return
  try {
    await usersStore.updateUser(editingUser.value.id, editingUserData.value)
    showToast('更新成功', 'success')
    showEditModal.value = false
    editingUser.value = null
  } catch (error) {
    showToast('更新失败', 'error')
  }
}

const handleDeleteUser = async (id: number) => {
  try {
    await usersStore.removeUser(id)
    showToast('删除成功', 'success')
  } catch (error) {
    showToast('删除失败', 'error')
  }
}

const toggleUserStatus = async (user: UserType) => {
  try {
    await usersStore.updateUser(user.id, { is_active: !user.is_active })
    showToast(user.is_active ? '已禁用用户' : '已启用用户', 'success')
  } catch (error) {
    showToast('操作失败', 'error')
  }
}
</script>

<template>
  <AppLayout title="用户管理">
    <div class="space-y-6">
      <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div class="relative flex-1 max-w-md">
          <Search class="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-gray-400" />
          <input
            v-model="searchQuery"
            type="text"
            placeholder="搜索用户..."
            class="w-full pl-10 pr-4 py-3 bg-white border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all"
          />
        </div>
      </div>

      <div class="bg-white rounded-xl shadow-md overflow-hidden">
        <table class="w-full">
          <thead class="bg-gray-50">
            <tr>
              <th class="px-6 py-4 text-left text-sm font-semibold text-gray-600">用户信息</th>
              <th class="px-6 py-4 text-left text-sm font-semibold text-gray-600">邮箱</th>
              <th class="px-6 py-4 text-center text-sm font-semibold text-gray-600">状态</th>
              <th class="px-6 py-4 text-center text-sm font-semibold text-gray-600">角色</th>
              <th class="px-6 py-4 text-right text-sm font-semibold text-gray-600">操作</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-gray-100">
            <tr v-for="user in filteredUsers" :key="user.id" class="hover:bg-gray-50 transition-colors">
              <td class="px-6 py-4">
                <div class="flex items-center space-x-3">
                  <div class="w-10 h-10 bg-gradient-to-r from-blue-500 to-indigo-600 rounded-full flex items-center justify-center">
                    <User class="w-5 h-5 text-white" />
                  </div>
                  <div>
                    <div class="font-medium text-gray-800">{{ user.username }}</div>
                    <div class="text-sm text-gray-500">{{ user.full_name || '-' }}</div>
                  </div>
                </div>
              </td>
              <td class="px-6 py-4 text-gray-700">{{ user.email }}</td>
              <td class="px-6 py-4">
                <div class="flex items-center justify-center">
                  <Switch
                    :model-value="user.is_active"
                    @change="toggleUserStatus(user)"
                    size="24"
                  />
                </div>
              </td>
              <td class="px-6 py-4 text-center">
                <span
                  v-if="user.is_superuser"
                  class="px-3 py-1 bg-red-100 text-red-600 rounded-full text-xs font-medium"
                >
                  管理员
                </span>
                <span
                  v-else
                  class="px-3 py-1 bg-gray-100 text-gray-600 rounded-full text-xs font-medium"
                >
                  普通用户
                </span>
              </td>
              <td class="px-6 py-4">
                <div class="flex items-center justify-end space-x-2">
                  <button
                    @click="openEditModal(user)"
                    class="p-2 text-blue-500 hover:bg-blue-50 rounded-lg transition-colors"
                  >
                    <Edit class="w-4 h-4" />
                  </button>
                  <button
                    @click="handleDeleteUser(user.id)"
                    class="p-2 text-red-500 hover:bg-red-50 rounded-lg transition-colors"
                  >
                    <Trash2 class="w-4 h-4" />
                  </button>
                </div>
              </td>
            </tr>
            <tr v-if="filteredUsers.length === 0">
              <td colspan="5" class="px-6 py-12 text-center text-gray-500">
                <p>暂无用户数据</p>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <Dialog v-model:show="showEditModal" title="编辑用户" @confirm="handleEditUser">
        <div class="space-y-4">
          <Field
            v-model="editingUserData.username"
            label="用户名"
            placeholder="请输入用户名"
          />
          <Field
            v-model="editingUserData.email"
            label="邮箱"
            placeholder="请输入邮箱"
          />
          <Field
            v-model="editingUserData.full_name"
            label="姓名"
            placeholder="请输入姓名"
          />
        </div>
      </Dialog>
    </div>
  </AppLayout>
</template>
