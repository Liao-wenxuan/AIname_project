export interface User {
  id: number
  username: string
  email: string
  full_name?: string
  is_active: boolean
  is_superuser: boolean
  created_at: string
  updated_at?: string
}

export interface UserSchema {
  id: number
  username: string
  email: string
  created_at?: string
}

export interface UserCreate {
  username: string
  email: string
  password: string
  full_name?: string
}

export interface UserUpdate {
  username?: string
  email?: string
  password?: string
  full_name?: string
  is_active?: boolean
}

export interface LoginIn {
  email: string
  password: string
}

export interface LoginOut {
  user: UserSchema
  token: string
}

export interface RegisterIn {
  username: string
  email: string
  password: string
  confirm_password: string
  code: string
}

export interface Book {
  id: number
  title: string
  author: string
  isbn: string
  price: number
  description?: string
  created_at: string
  updated_at?: string
}

export interface BookCreate {
  title: string
  author: string
  isbn: string
  price: number
  description?: string
}

export interface BookUpdate {
  title?: string
  author?: string
  isbn?: string
  price?: number
  description?: string
}

export interface NameIn {
  surname: string
  gender: '不限' | '男' | '女'
  length: '不限' | '单字' | '两字'
  other?: string
  exclude: string[]
}

export interface NameSchema {
  name: string
  reference: string
  moral: string
}

export interface NameOut {
  names: NameSchema[]
}

export interface ResponseOut {
  result: 'success' | 'failure'
}

export interface EmailCode {
  id: number
  email: string
  code: string
  created_at: string
  expires_at: string
}
