import { showToast as vantToast, closeToast, type ToastOptions } from 'vant'

type CustomToastType = 'success' | 'error' | 'warning' | 'loading'

export const toast = {
  success: (message: string) => {
    vantToast({
      message,
      type: 'success',
      duration: 2000,
    } as ToastOptions)
  },
  
  error: (message: string) => {
    vantToast({
      message,
      type: 'fail',
      duration: 2000,
    } as ToastOptions)
  },
  
  warning: (message: string) => {
    vantToast({
      message,
      type: 'fail',
      duration: 2000,
    } as ToastOptions)
  },
  
  loading: (message: string = '加载中...') => {
    vantToast({
      message,
      type: 'loading',
      duration: 0,
    } as ToastOptions)
  },
  
  close: () => {
    closeToast()
  },
}

export const showToast = (message: string, type: CustomToastType = 'success') => {
  switch (type) {
    case 'success':
      toast.success(message)
      break
    case 'error':
      toast.error(message)
      break
    case 'warning':
      toast.warning(message)
      break
    case 'loading':
      toast.loading(message)
      break
  }
}
